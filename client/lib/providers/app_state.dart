import 'package:flutter/material.dart';
import '../api/api_client.dart';
import '../models/media_item.dart';

class AppState extends ChangeNotifier {
  final ApiClient api = ApiClient();

  List<MediaItem> _media = [];
  bool _isLoading = false;
  String? _error;

  List<MediaItem> get media => _media;
  bool get isLoading => _isLoading;
  String? get error => _error;

  // Filters
  String? _selectedType;
  String? get selectedType => _selectedType;

  // Scan Status
  ScanStatus? _scanStatus;
  ScanStatus? get scanStatus => _scanStatus;

  Future<void> fetchMedia({String? type}) async {
    _isLoading = true;
    _error = null;
    _selectedType = type;
    notifyListeners();

    try {
      _media = await api.getMedia(type: type);
    } catch (e) {
      _error = e.toString();
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> search(String query) async {
    _isLoading = true;
    notifyListeners();
    try {
      _media = await api.searchMedia(query);
    } catch (e) {
      _error = e.toString();
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> startScan(String src, String dst, bool dryRun) async {
    await api.startScan(src, dst, dryRun);
    pollStatus();
  }

  Future<void> stopScan() async {
    await api.stopScan();
  }

  void pollStatus() async {
    // Simple polling loop
    try {
      _scanStatus = await api.getScanStatus();
      notifyListeners();
      if (_scanStatus?.isRunning == true) {
        Future.delayed(const Duration(seconds: 1), pollStatus);
      }
    } catch (e) {
      print("Poll error: $e");
    }
  }

  void setBaseUrl(String url) {
    api.setBaseUrl(url);
    fetchMedia(); // refresh
  }
}
