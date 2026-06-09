# Reference-Style Power BI Build Plan

## Design Concept

This dashboard follows the same professional storytelling pattern as the reference cricket analytics project, but it is converted for Bindisa Agriculture Private Limited.

## Page Mapping

| Reference Cricket Page | Agriculture Project Page |
|---|---|
| Player Analysis | Crop Analysis Board |
| Final 11 | Final Crop Portfolio |
| Player Profile Tooltip | Crop Profile |
| Criteria Filter | Crop, Year, Region, Season, Margin and Score Filters |
| Player Trend | Crop Revenue, Profit and Yield Trend |
| Scatter Plot | Yield vs Profit Margin Matrix |
| Combined Strength | Crop Portfolio Strength Radar |

## Page 1: Crop Analysis Board

Purpose: analyze all crops and rank them using business parameters.

Recommended visuals:

- Top navigation buttons: Crop Analysis, Final Portfolio, Crop Profile
- Slicers: Year, Crop, Region, Season
- Criteria panel: Profit Margin, Yield, Revenue, Selection Score
- Table: Crop, Role, Revenue, Profit, Yield, Margin, Score
- Bar chart: Crop score or profit
- Line chart: selected crop trend
- Scatter chart: Yield vs Profit Margin

## Page 2: Final Crop Portfolio

Purpose: select the best balanced crop portfolio for business planning.

Recommended visuals:

- Cards: Selected Crops, Portfolio Revenue, Portfolio Profit, Average Score
- Table: final selected crops by role
- Radar chart: Profit, Revenue, Yield, Margin strength
- Treemap: revenue allocation by crop role and crop
- Filters: year and region

## Page 3: Crop Profile

Purpose: detailed drill-through style crop page.

Recommended visuals:

- Crop selector
- Cards: Revenue, Profit, Production, Yield, Margin
- Line chart: crop revenue and profit by year
- Bar chart: crop profit by region
- Table: crop details by year and region

## DAX Measures

```DAX
Total Revenue = SUM(yearly_agriculture_data[revenue])
```

```DAX
Total Profit = SUM(yearly_agriculture_data[profit])
```

```DAX
Total Cost = SUM(yearly_agriculture_data[total_cost])
```

```DAX
Profit Margin % = DIVIDE([Total Profit], [Total Revenue]) * 100
```

```DAX
Average Yield = AVERAGE(yearly_agriculture_data[yield_tonnes_per_hectare])
```

```DAX
Cost Per Hectare = DIVIDE([Total Cost], SUM(yearly_agriculture_data[area_hectares]))
```

```DAX
Selection Score =
VAR ProfitScore =
    DIVIDE([Total Profit], CALCULATE([Total Profit], ALL(yearly_agriculture_data[crop]))) * 100
VAR RevenueScore =
    DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(yearly_agriculture_data[crop]))) * 100
VAR YieldScore =
    DIVIDE([Average Yield], CALCULATE([Average Yield], ALL(yearly_agriculture_data[crop]))) * 100
VAR MarginScore =
    DIVIDE([Profit Margin %], CALCULATE([Profit Margin %], ALL(yearly_agriculture_data[crop]))) * 100
RETURN
    ProfitScore * 0.35
    + RevenueScore * 0.25
    + YieldScore * 0.20
    + MarginScore * 0.20
```

## Professional Styling

- Use a dark green header bar.
- Use white chart panels with subtle borders.
- Keep slicers on the left or right as a criteria panel.
- Use rounded buttons for crop roles.
- Use conditional formatting in ranking tables.
- Use crop role colors: Cereals, Oilseeds, Cash Crops.
- Keep page titles short and business-focused.

