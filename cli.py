import argparse
import sys
from rich.console import Console
from rich.table import Table
from bot.client import get_client
from bot.orders import place_order
from bot.logging_config import setup_logger

console = Console()

def print_welcome():
    console.print("[bold blue]Binance Futures Trading Bot[/bold blue]")
    console.print("---------------------------------------")

def main():
    # Setup logging
    logger = setup_logger()
    
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot (Testnet)")
    parser.add_argument("--symbol", type=str, required=True, help="Trading Pair Symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL"], help="Order Side")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT"], dest="order_type", help="Order Type")
    parser.add_argument("--quantity", type=float, required=True, help="Order Quantity")
    parser.add_argument("--price", type=float, help="Order Price (Required for LIMIT orders)")
    parser.add_argument("--mock", action="store_true", help="Run in Mock Mode (No real API calls)")

    args = parser.parse_args()

    print_welcome()
    
    # Simple summary before execution
    console.print(f"[bold]Requesting Order:[/bold] {args.side} {args.symbol} {args.order_type} Qty={args.quantity} Price={args.price}")

    try:
        client = get_client(mock=args.mock)
        
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        console.print("[bold green]Order Placed Successfully![/bold green]")
        
        # Display response details
        table = Table(title="Order Details")
        table.add_column("Field", style="cyan")
        table.add_column("Value", style="magenta")
        
        table.add_row("Order ID", str(response.get('orderId')))
        table.add_row("Status", str(response.get('status')))
        table.add_row("Symbol", str(response.get('symbol')))
        table.add_row("Side", str(response.get('side')))
        table.add_row("Type", str(response.get('type')))
        table.add_row("Executed Qty", str(response.get('executedQty')))
        table.add_row("Avg Price", str(response.get('avgPrice')))
        
        console.print(table)
        
    except Exception as e:
        console.print(f"[bold red]Failed to place order:[/bold red] {e}")
        # Log is already handled in lower layers, but we exit with error code
        sys.exit(1)

if __name__ == "__main__":
    main()
