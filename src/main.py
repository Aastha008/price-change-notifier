from rich.console import Console
from src.core import PriceMonitor
from src.database import Database
import uvicorn
import threading

console = Console()

def run_app():
    db = Database()
    monitor = PriceMonitor(db)
    monitor.start()
    console.print("[bold green]Price Monitor Started![/bold green]")
    uvicorn.run("src.api:app", host="0.0.0.0", port=8000)

if __name__ == "__main__":
    run_app()