import typer
from rich import print
from rich.prompt import Prompt, FloatPrompt
from rich.console import Console

from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import *
from bot.logger import setup_logger

app = typer.Typer()
console = Console()


@app.command()
def trade():
    setup_logger()

    console.print("\n [bold cyan]Binance Futures Trading Bot[/bold cyan]\n")

    # Input
    symbol = Prompt.ask("Enter Symbol", default="BTCUSDT")

    side = Prompt.ask(
        "Select Side",
        choices=["BUY", "SELL"],
        default="BUY"
    )

    order_type = Prompt.ask(
        "Select Order Type",
        choices=["MARKET", "LIMIT", "STOP_LIMIT"],
        default="MARKET"
    )

    quantity = FloatPrompt.ask("Enter Quantity")

    price = None
    stop_price = None

    if order_type in ["LIMIT", "STOP_LIMIT"]:
        price = FloatPrompt.ask("Enter Price")

    if order_type == "STOP_LIMIT":
        stop_price = FloatPrompt.ask("Enter Stop Price")

    try:
        # Validation
        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(quantity)
        validate_price(price, order_type)
        validate_stop_price(stop_price, order_type)

        client = BinanceClient().get_client()

        console.print("\n [bold yellow]ORDER REQUEST[/bold yellow]")
        console.print({
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "price": price,
            "stop_price": stop_price
        })

        # Confirmation
        confirm = Prompt.ask("Confirm order? (y/n)", choices=["y", "n"], default="y")
        if confirm == "n":
            console.print(" [bold red]Order cancelled[/bold red]")
            return

        # Place order
        order = place_order(
            client,
            symbol,
            side,
            order_type,
            quantity,
            price,
            stop_price
        )

        console.print("\n [bold yellow]ORDER RESPONSE[/bold yellow]")
        console.print(f"Order ID: {order.get('orderId')}")
        console.print(f"Status: {order.get('status')}")
        console.print(f"Executed Qty: {order.get('executedQty')}")
        console.print(f"Avg Price: {order.get('avgPrice', 'N/A')}")

        console.print("\n [bold green]Order placed successfully[/bold green]")

    except Exception as e:
        console.print(f"\n [bold red]Error: {str(e)}[/bold red]")


if __name__ == "__main__":
    app()