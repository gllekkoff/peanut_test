import argparse


def parse():
    """Parse CLI arguments: pool reserves, fee rate, swap direction, and input amount."""
    parser = argparse.ArgumentParser()

    parser.add_argument("--reserveA", type=float)
    parser.add_argument("--reserveB", type=float)
    parser.add_argument("--fee", type=float)
    parser.add_argument("--direction", type=str)
    parser.add_argument("--amountIn", type=float)

    return parser.parse_args()


def amountInFee(amountIn, fee):
    """Deduct the protocol fee from the input amount"""
    return amountIn * (1 - fee)


def calculate_amount_out(rIn, rOut, amountIn):
    """Constant-product formula: amountOut = rOut * amountIn / (rIn + amountIn)"""
    return rOut * amountIn / (rIn + amountIn)


def spot_price(rIn, rOut):
    """Price of the input token before the swap (without fee)"""
    return rOut / rIn


def slippage(spotPrice, effectivePrice):
    """Percentage difference between spot price and the actual execution price"""
    return (spotPrice - effectivePrice) / spotPrice * 100


def effective_price(amountOut, amountIn, fee):
    """Effective price after accounting for the protocol fee"""
    return amountOut / amountInFee(amountIn, fee)


def main():
    args = parse()
    reserveA = args.reserveA
    reserveB = args.reserveB
    fee = args.fee
    direction = args.direction
    amountIn = args.amountIn

    # AtoB = sell A, buy B
    # BtoA = sell B, buy A
    if direction == "AtoB":
        amountOut = calculate_amount_out(reserveA, reserveB, amountInFee(amountIn, fee))
        newReserveA = reserveA + amountIn
        newReserveB = reserveB - amountOut
        spt_Price = spot_price(reserveA, reserveB)

    else:
        amountOut = calculate_amount_out(reserveB, reserveA, amountInFee(amountIn, fee))
        newReserveA = reserveA - amountOut
        newReserveB = reserveB + amountIn
        spt_Price = spot_price(reserveB, reserveA)
        
    eff_Price = effective_price(amountOut, amountIn, fee)

    print(f"Amount out: {amountOut:.3f}")
    print(f"New Reserve A: {newReserveA:.3f}")
    print(f"New Reserve B: {newReserveB:.3f}")
    print(f"Effective price: {eff_Price:.3f}")
    print(f"Spot price: {spt_Price:.3f}")
    print(f"Slippage: {slippage(spt_Price, eff_Price):.3f}")


if __name__ == "__main__":
    main()
