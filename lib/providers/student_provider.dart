// lib/providers/student_provider.dart
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../models/student_models.dart';
import '../services/api_services.dart'; // <--- Sudah disesuaikan menjadi 'service' tanpa 's'

class StudentProvider extends ChangeNotifier {
  final ApiService _apiService = ApiService();

  bool _isLoading = true;
  bool _isDemo = false;
  String? _errorMessage;
  StudentProfile? _profile;
  List<KelasKuliah> _daftarKelas = [];

  bool get isLoading => _isLoading;
  bool get isDemo => _isDemo;
  String? get errorMessage => _errorMessage;
  StudentProfile? get profile => _profile;
  List<KelasKuliah> get daftarKelas => _daftarKelas;

  StudentProvider() {
    fetchDataAkademik();
  }

  // Menarik data nyata dari server backend
  Future<void> fetchDataAkademik() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      // Menjalankan request API
      final profileData = await _apiService.getProfile();
      final kelasData = await _apiService.getKelasAktif();

      _profile = profileData;
      _daftarKelas = kelasData;
    } catch (e) {
      // Tanpa backend (mis. APK demo di HP), pakai data contoh bawaan.
      final demoOk = await _loadDemoData();
      if (!demoOk) _errorMessage = e.toString();
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<bool> _loadDemoData() async {
    try {
      final profileJson =
          json.decode(await rootBundle.loadString('assets/demo/profile.json'));
      final kelasJson =
          json.decode(await rootBundle.loadString('assets/demo/kelas.json'));

      _profile = StudentProfile.fromJson(profileJson as Map<String, dynamic>);
      _daftarKelas = (kelasJson as List)
          .map((e) => KelasKuliah.fromJson(e as Map<String, dynamic>))
          .toList();
      _isDemo = true;
      return true;
    } catch (_) {
      return false;
    }
  }

  // Proses validasi scan QR presensi kuliah langsung ke server API
  Future<bool> prosesPresensi(String qrCode) async {
    _isLoading = true;
    notifyListeners();

    bool isSuccess = false;
    try {
      isSuccess = await _apiService.validateQRPresensi(qrCode);
    } catch (e) {
      debugPrint("Error presensi API: $e");
    } finally {
      _isLoading = false;
      notifyListeners();
    }

    return isSuccess;
  }
}
