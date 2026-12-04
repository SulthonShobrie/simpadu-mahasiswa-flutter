// Uji mode demo offline: API gagal -> data contoh dari assets/demo dipakai.
import 'dart:io';

import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:simpadu/providers/student_provider.dart';

class _DeadClient implements HttpClient {
  @override
  Future<HttpClientRequest> openUrl(String method, Uri url) async =>
      throw const SocketException('tidak ada server');
  @override
  Future<HttpClientRequest> getUrl(Uri url) async =>
      throw const SocketException('tidak ada server');
  @override
  Future<HttpClientRequest> postUrl(Uri url) async =>
      throw const SocketException('tidak ada server');
  @override
  void close({bool force = false}) {}
  @override
  dynamic noSuchMethod(Invocation i) => null;
}

class _Dead extends HttpOverrides {
  @override
  HttpClient createHttpClient(SecurityContext? context) => _DeadClient();
  @override
  String findProxyFromEnvironment(Uri url, Map<String, String>? environment) => 'DIRECT';
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  test('API mati -> pakai data contoh bawaan', () async {
    dotenv.loadFromString(envString: 'API_KELOMPOK_3=http://127.0.0.1:8874');
    HttpOverrides.global = _Dead();

    final provider = StudentProvider();
    await provider.fetchDataAkademik();

    expect(provider.isDemo, isTrue, reason: 'harus jatuh ke mode demo');
    expect(provider.profile?.nama, isNotEmpty);
    expect(provider.daftarKelas.length, greaterThanOrEqualTo(3));
    expect(provider.errorMessage, isNull);
  });
}
