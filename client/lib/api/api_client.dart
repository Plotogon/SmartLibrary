import 'dart:convert';
import 'dart:io';
import 'package:flutter/foundation.dart'; // for kIsWeb
import 'package:http/http.dart' as http;
import '../models/media_item.dart';

class ApiClient {
  // Configurable base URL
  String? _overrideBaseUrl;

  String get baseUrl {
    if (_overrideBaseUrl != null) return _overrideBaseUrl!;

    if (kIsWeb) {
      return "http://127.0.0.1:8000";
    }
    // Android Emulator special IP
    if (!kIsWeb && Platform.isAndroid) {
      // Logic to distinguish emulator vs real device is hard without libs,
      // but 10.0.2.2 is safe default for emulator.
      // User can override in settings for real device.
      return "http://10.0.2.2:8000";
    }
    // Windows / iOS Simulator
    return "http://127.0.0.1:8000";
  }

  void setBaseUrl(String url) {
    _overrideBaseUrl = url;
  }

  Future<List<MediaItem>> getMedia({
    String? type,
    String? domain,
    String? subgenre,
  }) async {
    final queryParams = <String, String>{};
    if (type != null && type.isNotEmpty) queryParams['type'] = type;
    if (domain != null && domain.isNotEmpty) queryParams['domain'] = domain;
    if (subgenre != null && subgenre.isNotEmpty) {
      queryParams['subgenre'] = subgenre;
    }

    final uri = Uri.parse(
      '$baseUrl/api/media',
    ).replace(queryParameters: queryParams);

    try {
      final response = await http.get(uri);
      if (response.statusCode == 200) {
        final List<dynamic> data = json.decode(response.body);
        return data.map((json) => MediaItem.fromJson(json)).toList();
      } else {
        throw Exception('Failed to load media: ${response.statusCode}');
      }
    } catch (e) {
      throw Exception('Error fetching media: $e');
    }
  }

  Future<List<MediaItem>> searchMedia(String query) async {
    final uri = Uri.parse(
      '$baseUrl/api/search',
    ).replace(queryParameters: {'q': query});

    final response = await http.get(uri);
    if (response.statusCode == 200) {
      final List<dynamic> data = json.decode(response.body);
      return data.map((json) => MediaItem.fromJson(json)).toList();
    }
    throw Exception('Failed to search media');
  }

  // Scan Actions
  Future<void> startScan(String scanPath, String destPath, bool dryRun) async {
    final uri = Uri.parse('$baseUrl/api/scan/start');
    final response = await http.post(
      uri,
      headers: {'Content-Type': 'application/json'},
      body: json.encode({
        'scan_path': scanPath,
        'dest_path': destPath,
        'dry_run': dryRun,
      }),
    );
    if (response.statusCode != 200) {
      throw Exception('Failed to start scan');
    }
  }

  Future<ScanStatus> getScanStatus() async {
    final uri = Uri.parse('$baseUrl/api/scan/status');
    final response = await http.get(uri);
    if (response.statusCode == 200) {
      return ScanStatus.fromJson(json.decode(response.body));
    }
    throw Exception('Failed to get status');
  }

  Future<void> stopScan() async {
    await http.post(Uri.parse('$baseUrl/api/scan/stop'));
  }

  // System actions
  Future<String?> pickFolderOnServer() async {
    // Only works if running on the same machine (Windows/Web on localhost)
    try {
      final uri = Uri.parse('$baseUrl/api/system/pick-folder');
      final response = await http.post(uri);
      if (response.statusCode == 200) {
        final data = json.decode(response.body);
        return data['path'] as String?;
      }
    } catch (e) {
      print("Pick folder failed (maybe not on host): $e");
    }
    return null;
  }
}
