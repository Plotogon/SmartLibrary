class MediaItem {
  final int id;
  final String type;
  final String title;
  final String authorArtist;
  final String domain;
  final String subgenre;
  final int? year;
  final String format;
  final String path;
  final String? coverUrl;
  final String source;
  final double confidence;

  MediaItem({
    required this.id,
    required this.type,
    required this.title,
    required this.authorArtist,
    required this.domain,
    required this.subgenre,
    this.year,
    required this.format,
    required this.path,
    this.coverUrl,
    required this.source,
    required this.confidence,
  });

  factory MediaItem.fromJson(Map<String, dynamic> json) {
    return MediaItem(
      id: json['id'] as int,
      type: json['type'] as String? ?? 'Unknown',
      title: json['title'] as String? ?? 'Untitled',
      authorArtist: json['author_artist'] as String? ?? 'Unknown',
      domain: json['domain'] as String? ?? 'Other',
      subgenre: json['subgenre'] as String? ?? 'General',
      year: json['year'] as int?,
      format: json['format'] as String? ?? '',
      path: json['path'] as String? ?? '',
      coverUrl: json['cover_url'] as String?,
      source: json['source'] as String? ?? 'Local',
      confidence: (json['confidence'] as num?)?.toDouble() ?? 0.0,
    );
  }
}

class ScanStatus {
  final bool isRunning;
  final String currentAction;
  final int total;
  final int processed;
  final int moved;
  final int errors;
  final int dirsCreated;
  final int dirsScanned;

  ScanStatus({
    required this.isRunning,
    required this.currentAction,
    required this.total,
    required this.processed,
    required this.moved,
    required this.errors,
    required this.dirsCreated,
    required this.dirsScanned,
  });

  factory ScanStatus.fromJson(Map<String, dynamic> json) {
    return ScanStatus(
      isRunning: json['is_running'] as bool? ?? false,
      currentAction: json['current_action'] as String? ?? '',
      total: json['total'] as int? ?? 0,
      processed: json['processed'] as int? ?? 0,
      moved: json['moved'] as int? ?? 0,
      errors: json['errors'] as int? ?? 0,
      dirsCreated: json['dirs_created'] as int? ?? 0,
      dirsScanned: json['dirs_scanned'] as int? ?? 0,
    );
  }
}
