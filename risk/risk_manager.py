import constants
from config.config import Config

class RiskManager:
    def __init__(self, config: Config):
        self.config = config

    def calculate_risk_amount(self):
        """
        How much money we are willing to lose per trade
        100 is be cause we're converting 1% to 0.01
        This function returns the value in currency, 
        for example if it returns 10, it is $10. 
        the currency is based on the account balance currency
        """
        return self.config.account_balance * (self.config.risk_percent / 100)

    def calculate_pip_value(self, lot_size):
        """
        Approx pip value for EUR/USD
        1 standard lot ≈ $10 per pip; dollar amount changes based on the symbol
        for Example USD/JPY
        1 standard lot = $6.29 or 1000 JPY Yen per pip
        """
        return lot_size * self.config.pip_per_lot_val

    def calculate_lot_size(self, stop_loss_pips):
        """
        Determines safe lot size based on risk
        """

        risk_amount = self.calculate_risk_amount()

        # avoid division errors; prevent from dividing by 0 and negative numbers
        if stop_loss_pips <= 0:
            return 0.01

        # lot size formula
        lot_size = risk_amount / (stop_loss_pips * self.config.pip_per_lot_val)

        # safety limits
        if lot_size < constants.MIN_LOTSIZE:
            return constants.MIN_LOTSIZE

        if lot_size > constants.MAX_LOTSIZE:
            return constants.MAX_LOTSIZE

        return round(lot_size, 2) # rounding lotsize to 2 decimal places