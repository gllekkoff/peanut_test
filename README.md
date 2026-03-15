# Test task

Author: Roman Pavlosiuk

## Formulas

**Constant-product invariant:**
```
reserveA * reserveB = k
```

**Fee-adjusted input:**
```
amountInAfterFee = amountIn * (1 - fee)
```

**Amount out:**
```
amountOut = reserveOut * amountInAfterFee / (reserveIn + amountInAfterFee)
```

**Spot price:**
```
spotPrice = reserveOut / reserveIn
```

**Effective price:**
```
effectivePrice = amountOut / amountInAfterFee
```

**Slippage:**
```
slippage (%) = (spotPrice - effectivePrice) / spotPrice * 100
```

---

## Scenarios

Pool: `reserveA = 1000`, `reserveB = 1000`, `fee = 0.3%`, direction: A → B

| Scenario | amountIn | % of pool | amountOut | Effective price | Slippage  |
|----------|----------|-----------|-----------|-----------------|-----------|
| Small    | 10       | 1%        | 9.872     | 0.990           | 0.987%    |
| Medium   | 100      | 10%       | 90.661    | 0.909           | 9.066%    |
| Large    | 500      | 50%       | 332.666   | 0.667           | 33.267%   |

---

## Conclusions

- **Slippage grows non-linearly with trade size** Going from 1% to 10% of the pool (10×) increases slippage almost 9 times, and going to 50% pushes it to 33% — the relationship is convex, not linear.
- **Large swaps significantly move the pool price** A 50% swap leaves reserves at 1500/500, shifting the post-trade spot price from 1.0 to nearly 0.33 — price impact compounds on top of slippage.
- **Small trades are near-ideal** At 1% of pool depth, slippage is under 1% — the constant-product formula closely approximates a fixed-price trade at that scale.
