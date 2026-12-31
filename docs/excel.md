# Excel walkthrough · Five lines, three orders

**English** | [简体中文](excel.zh-CN.md)

[Back to the README](../README.md) · [Sample CSV](sales.csv) · [macOS practice page trial](verification.en.md)

**This is a worked example using synthetic data.** The cards and reports below illustrate what to exchange. No Excel session was recorded or verified. You can check the arithmetic by hand.

## Agree on the result in the planning chat

> In the open test workbook Sales.xlsx, report sales and unique orders by region. Treat E as East. Sum every sales line, but count each order ID only once per region. Keep the CSV unchanged. Create a sales PivotTable. Ask before adding any extra table. Stop before saving or sharing.

Start with a disposable workbook and the [sample CSV](sales.csv). A17 has two sales lines. Both contribute to revenue. Together they represent one order. Use `4827` as the example task ID below. In a real conversation, follow the ID on your own card.

| Region | Order | Sales (USD) |
| --- | --- | ---: |
| East | A17 | 30 |
| E | A17 | 20 |
| East | A18 | 40 |
| West | B19 | 25 |
| West | B19 | 35 |

## R1 · Prepare the data

These cards are for a supervised exercise. Ask Skydive to explain the controls first and stop on any mismatch. Start each round yourself. Check the report against the screen and send it to the same conversation.

> **Card 4827 R1**<br>
> **Target** — Excel, Sales.xlsx. Leave the CSV untouched.<br>
> **Done** — Nothing imported yet.<br>
> **Actions** — Import the CSV into a new sheet, change the exact Region value `E` to `East` in the working copy and check the row count.<br>
> **Stop** — After five data rows are visible, or earlier if the data differs. Do not save or share.<br>
> **Report** — Show the ID, round, status, changes and row count on screen only.

> **4827 R1 · Stage complete** — Five lines imported. The working sheet shows three East rows and two West rows. The CSV is unchanged.

## R2 · Report a missing option

> **Card 4827 R2**<br>
> **Target** — Sales.xlsx, regional totals.<br>
> **Done** — Five clean sales lines. Keep all five.<br>
> **Actions** — Check the working sheet, create a PivotTable showing the sum of Sales by Region and inspect the summary options for OrderID.<br>
> **Stop** — Report which count options are visible before choosing one. Do not save or share.<br>
> **Report** — Show the East sales total and available count options on screen only.

Suppose [Distinct Count](https://support.microsoft.com/en-us/excel/change-the-summary-function-or-custom-calculation-for-a-field-in-a-pivottable) is missing. Excel offers it for PivotTables that use the Data Model. Report what you see without guessing the cause.

> **4827 R2 · Blocked** — Built the sales PivotTable. East shows USD 90. Count is available. Distinct Count is missing.

The planner can now use the original counting rule. A regular count would give East three orders. Dropping A17's second line would lose USD 20. The planner asks whether it may build a separate list of unique pairs.

> **Your decision** — Yes. Use E1:F4 on the imported sheet for the list, including headers, only if the range is empty. Keep the sales PivotTable and all five rows unchanged.

## R3 · Resume without rebuilding the sales report

> **Card 4827 R3**<br>
> **Target** — Sales.xlsx, E1:F4 on the imported sheet.<br>
> **Done** — The sales PivotTable is complete. Leave it and the working data unchanged.<br>
> **Actions** — Verify the sales totals, copy unique Region and OrderID pairs with headers to the empty range and check the pairs.<br>
> **Stop** — Stop before writing if any target cell is occupied. Otherwise stop when the list is visible. Do not save or share.<br>
> **Report** — Show the pairs on screen only. Flag any count other than three.

One option is to [copy unique records](https://support.microsoft.com/en-gb/excel/get-started/filter-for-unique-values-or-remove-duplicate-values) from just the two key columns. Including Sales would make A17’s lines different again.

> **4827 R3 · Stage complete** — The list contains East/A17, East/A18 and West/B19. The sales PivotTable is unchanged.

## R4 · Check both measures

> **Card 4827 R4**<br>
> **Target** — Sales.xlsx, regional order counts from the approved list in E1:F4.<br>
> **Done** — Three verified pairs. Keep the original totals and all source rows.<br>
> **Actions** — Check the pairs, count OrderID by Region from that list and compare the results with the sales PivotTable.<br>
> **Stop** — Show both summaries. Do not save or share.<br>
> **Report** — Show the counts, totals and remaining row count on screen only.

Check that all five sales lines remain, three for East and two for West. Compare the two summaries with these expected figures.

| Region | Orders | Sales (USD) |
| --- | ---: | ---: |
| East | 2 | 90 |
| West | 1 | 60 |
| **Total** | **3** | **150** |

> **4827 R4 · Complete** — East has two orders and West has one. All five sales lines remain, totaling USD 150.

Send the final report only after checking the figures. If a value differs, report the discrepancy instead of treating the expected result as evidence.

## Reproduce the draft screenshots

Open [the offline page](https://github.com/zyfan666/skydive-handoff/releases/latest/download/handoff.html) and choose **日常使用**. The two screenshots in the README came from the unmodified report form with the following sample inputs. Clear the three text fields between rounds.

Set the task ID to `4827` for both drafts.

| [Round 2](report-blocked.png) | Sample input |
| --- | --- |
| Status | 受阻 (Blocked) |
| Progress | Built the sales PivotTable |
| Screen | Excel shows $90 for East |
| Issue | Count is available. Distinct Count is missing. |

| [Round 4](report-complete.png) | Sample input |
| --- | --- |
| Status | 完成 (Complete) |
| Progress | Counted unique orders by region |
| Screen | `East has 2 orders ($90). West has 1 ($60).` |
| Evidence | All 5 lines preserved. Sales still total $150. |

The form formats your entries into a draft. It cannot inspect a workbook or verify any of the numbers.
