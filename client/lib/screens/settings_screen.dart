import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/app_state.dart';

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({super.key});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  final TextEditingController _urlController = TextEditingController();

  @override
  void initState() {
    super.initState();
    final state = context.read<AppState>();
    // Pre-fill with current base URL logic (approximation)
    // In reality AppState should persist this preference.
    _urlController.text = state.api.baseUrl;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Settings")),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          children: [
            TextField(
              controller: _urlController,
              decoration: const InputDecoration(
                labelText: "Server API URL",
                hintText: "http://192.168.1.x:8000",
                helperText: "Use 10.0.2.2 for Android Emulator",
                border: OutlineInputBorder(),
              ),
            ),
            const SizedBox(height: 20),
            FilledButton(
              onPressed: () {
                final url = _urlController.text;
                if (url.isNotEmpty) {
                  context.read<AppState>().setBaseUrl(url);
                  ScaffoldMessenger.of(
                    context,
                  ).showSnackBar(const SnackBar(content: Text("URL Updated")));
                }
              },
              child: const Text("Save Connection Settings"),
            ),
          ],
        ),
      ),
    );
  }
}
