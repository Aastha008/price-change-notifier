from apscheduler.schedulers.background import BackgroundScheduler
from src.database import Database
from src.scraper import Scraper

class PriceMonitor:
    def __init__(self, db: Database):
        self.db = db
        self.scheduler = BackgroundScheduler()

    def check_prices(self):
        products = self.db.get_all_products()
        for p in products:
            try:
                current_price = Scraper.get_price(str(p.url))
                self.db.update_price(p.id, current_price)
                if current_price <= p.target_price:
                    print(f"ALERT: {p.name} is now ${current_price}!")
            except Exception as e:
                print(f"Error checking {p.name}: {e}")

    def start(self):
        self.scheduler.add_job(self.check_prices, 'interval', minutes=30)
        self.scheduler.start()