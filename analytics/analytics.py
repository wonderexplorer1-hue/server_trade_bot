class Analytic:
    def __init__(self):
        self.total_trades = 0
        self.wins = 0,
        self.losses= 0,
        self.win_rate= 0.0,
        self.profit_factor= 0.0,
        self.max_drawdown= 0.0,
        self.average_win= 0.0,
        self.average_loss= 0.0,
        self.largest_win= 0.0,
        self.largest_loss= 0.0,
        self.net_profit= 0.0,
        self.final_balance= 0.0,
        self.spread_cost_total= 0.0,
        self.commission_total= 0.0,

    def set_analytic_data(self, analytic_data: object):
        for key, value in analytic_data:
            setattr(self, key, value)

    def run_analytic_from_file(self, filename):
        