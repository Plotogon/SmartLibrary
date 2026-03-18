import 'dart:io';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:file_picker/file_picker.dart';
import '../providers/app_state.dart';

class ScannerScreen extends StatefulWidget {
  const ScannerScreen({super.key});

  @override
  State<ScannerScreen> createState() => _ScannerScreenState();
}

class _ScannerScreenState extends State<ScannerScreen> {
  final TextEditingController _srcController = TextEditingController();
  final TextEditingController _dstController = TextEditingController(
    text: 'C:/Library',
  ); // Default
  bool _dryRun = true;

  Future<void> _pickFolder(TextEditingController controller) async {
    // Try Native Picker first if supported (Windows/Mobile)
    String? path = await FilePicker.platform.getDirectoryPath();
    if (path != null) {
      controller.text = path;
    } else {
      // Check if cancelled or not supported
    }
  }

  // Alternative for Remote Server (Web/Phone controlling PC)
  Future<void> _pickFolderOnServer(BuildContext context) async {
    final state = context.read<AppState>();
    String? path = await state.api.pickFolderOnServer();
    if (path != null) {
      _srcController.text = path;
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text("Could not pick folder on server.")),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final state = context.watch<AppState>();
    final status = state.scanStatus;

    return Scaffold(
      appBar: AppBar(title: const Text('Scanner')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  children: [
                    TextField(
                      controller: _srcController,
                      decoration: InputDecoration(
                        labelText: 'Source Directory',
                        suffixIcon: IconButton(
                          icon: const Icon(Icons.folder_open),
                          onPressed: () => _pickFolder(_srcController),
                          tooltip: "Pick Local Folder",
                        ),
                        helperText: "For server pick, use the button below",
                      ),
                    ),
                    Align(
                      alignment: Alignment.centerRight,
                      child: TextButton.icon(
                        icon: const Icon(Icons.cloud_upload),
                        label: const Text("Pick on Server (Remote)"),
                        onPressed: () => _pickFolderOnServer(context),
                      ),
                    ),
                    const SizedBox(height: 10),
                    TextField(
                      controller: _dstController,
                      decoration: InputDecoration(
                        labelText: 'Destination Directory',
                        suffixIcon: IconButton(
                          icon: const Icon(Icons.folder_open),
                          onPressed: () => _pickFolder(_dstController),
                        ),
                      ),
                    ),
                    const SizedBox(height: 10),
                    SwitchListTile(
                      title: const Text('Dry Run (Simulate only)'),
                      value: _dryRun,
                      onChanged: (v) => setState(() => _dryRun = v),
                    ),
                    const SizedBox(height: 20),
                    SizedBox(
                      width: double.infinity,
                      child: FilledButton.icon(
                        onPressed: (status?.isRunning ?? false)
                            ? () => state.stopScan()
                            : () => state.startScan(
                                _srcController.text,
                                _dstController.text,
                                _dryRun,
                              ),
                        icon: Icon(
                          (status?.isRunning ?? false)
                              ? Icons.stop
                              : Icons.play_arrow,
                        ),
                        label: Text(
                          (status?.isRunning ?? false)
                              ? 'STOP SCAN'
                              : 'START SCAN',
                        ),
                        style: FilledButton.styleFrom(
                          backgroundColor: (status?.isRunning ?? false)
                              ? Colors.red
                              : null,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 20),
            if (status != null) ...[
              const Text(
                'Status',
                style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
              ),
              const Divider(),
              ListTile(
                title: Text('Current Action: ${status.currentAction}'),
                subtitle: LinearProgressIndicator(
                  value: status.total > 0
                      ? status.processed / status.total
                      : null,
                ),
              ),
              _buildStatRow(
                'Processed',
                '${status.processed} / ${status.total}',
              ),
              _buildStatRow('Moved/Copied', '${status.moved}'),
              _buildStatRow('Errors', '${status.errors}', color: Colors.red),
            ],
          ],
        ),
      ),
    );
  }

  Widget _buildStatRow(String label, String value, {Color? color}) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4, horizontal: 16),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Text(label),
          Text(
            value,
            style: TextStyle(fontWeight: FontWeight.bold, color: color),
          ),
        ],
      ),
    );
  }
}
