import logging
import argparse
import time
from pathlib import Path
from src.pipeline.runner import runner
from src.core.stats import stats

# Setup Logging
logging.basicConfig(
    filename='library_organizer.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
console = logging.StreamHandler()
console.setLevel(logging.INFO)
logging.getLogger('').addHandler(console)

def main():
    parser = argparse.ArgumentParser(description="Universal Media Catalog Organizer")
    parser.add_argument("--scan", type=str, required=True, help="Input directory to scan")
    parser.add_argument("--dest", type=str, default="Media", help="Output directory root")
    parser.add_argument("--apply", action="store_true", help="Apply changes (disable dry-run)")
    args = parser.parse_args()
    
    root_scan = Path(args.scan)
    root_dest = Path(args.dest)
    dry_run = not args.apply
    
    if not root_scan.exists():
        logging.error(f"Scan path not found: {root_scan}")
        return

    logging.info(f"Starting Scan: {root_scan}")
    logging.info(f"Mode: {'APPLY' if args.apply else 'DRY-RUN'}")
    
    # Start via runner
    runner.start_scan(str(root_scan), str(root_dest), dry_run)
    
    # Poll stats for CLI output
    try:
        while stats.is_running:
            print(f"\r{stats.current_action} | Processed: {stats.processed_count}/{stats.total_scanned} | Errors: {stats.errors_count}", end="")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nStopping...")
        stats.is_running = False
        
    print(f"\nDone. Processed: {stats.processed_count}. Moved: {stats.moved_count}. Errors: {stats.errors_count}")

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()
