import constants


class TradeMonitor:

    def __init__(self, config):
        self.config = config

    def check_position(self, position, candle):

        high = candle[constants.HIGH]
        low = candle[constants.LOW]

        # ---- BUY positions ----
        if position.signal == constants.BUY:

            # stop loss hit
            if low <= position.stop_loss:

                profit = self.calculate_profit(
                    position,
                    position.stop_loss
                )

                position.close(position.stop_loss, profit)

            # take profit hit
            elif high >= position.take_profit:

                profit = self.calculate_profit(
                    position,
                    position.take_profit
                )

                position.close(position.take_profit, profit)

        # ---- SELL positions ----
        elif position.signal == constants.SELL:

            if high >= position.stop_loss:

                profit = self.calculate_profit(
                    position,
                    position.stop_loss
                )

                position.close(position.stop_loss, profit)

            elif low <= position.take_profit:

                profit = self.calculate_profit(
                    position,
                    position.take_profit
                )

                position.close(position.take_profit, profit)

        return position

    def calculate_profit(self, position, exit_price):

        if position.signal == constants.BUY:

            price_difference = (
                exit_price - position.entry_price
            )

        else:

            price_difference = (
                position.entry_price - exit_price
            )

        pips = (
            price_difference /
            self.config.pip_index
        )

        pip_value = position.lot_size * 10

        return round(pips * pip_value, 2)