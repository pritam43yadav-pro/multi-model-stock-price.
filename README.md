# STOCKWISE AI 📈
## Multi-Agent AI Stock Market Intelligence, Nowcasting, Forecasting & Risk-Aware Trading Decision Support System

STOCKWISE AI is an enterprise-grade AI-powered stock market intelligence and decision-support system designed for the Indian National Stock Exchange (NSE). It combines Artificial Intelligence, Machine Learning, Multi-Horizon Time-Series Forecasting, Fundamental Analysis, Technical Analysis, Explainable AI (SHAP), Trade Loss Autopsies, and Risk Management into an interactive decision cockpit.

---

## 🏗️ System Architecture

```
STOCKWISE AI ARCHITECTURE
┌────────────────────────────────────────────────────────────────────────┐
│                          CENTRAL AI ORCHESTRATOR                       │
│      (Consensus Engine, Conflict Resolution Matrix, Explainable AI)     │
└────────────────────────────────────▲───────────────────────────────────┘
                                     │
         ┌───────────────────────────┼───────────────────────────┐
         │                           │                           │
┌────────┴─────────────┐   ┌─────────┴────────────┐   ┌──────────┴───────────┐
│       AGENT 1:       │   │       AGENT 2:       │   │       AGENT 3:       │
│ FUNDAMENTAL RESEARCH │   │  MARKET & TECHNICAL  │   │  RISK, DECISION &    │
│        AGENT         │   │  INTELLIGENCE AGENT  │   │   TRADE INTELLIGENCE │
├──────────────────────┤   ├──────────────────────┤   ├──────────────────────┤
│ • Solvency & Debt    │   │ • 53+ Tech Indicators│   │ • Position Sizing    │
│ • P/E, P/B Valuation │   │ • Pattern Recognition│   │ • Dynamic ATR Stops  │
│ • ROE, ROCE, Margins │   │ • Market Regimes     │   │ • 1:2 R:R Target     │
│ • Quarterly Growth   │   │ • XGBoost/LightGBM/RF│   │ • Capital Guardrails │
└──────────────────────┘   └──────────────────────┘   └──────────────────────┘
```

---

## 🚀 Key Modules & Capabilities

1. **Three Specialized AI Agents**:
   - **Fundamental Research Agent**: Comprehensive 25-factor financial health analysis, industry P/E comparison, solvency, and balance sheet scoring.
   - **Market & Technical Intelligence Agent**: 53+ technical features (SMA, EMA, RSI, MACD, Bollinger Bands, VWAP, ATR, Stochastic, ADX, OBV), candlestick pattern recognition, and market regime detection.
   - **Risk, Decision & Trade Intelligence Agent**: Dynamic entry, ATR-based stop-loss, asymmetric profit targets, position sizing (1.5% fixed fractional risk), and pre-trade safety validation.
2. **Central AI Orchestrator**:
   - Resolves conflicts (e.g. falling-knife value traps, speculative momentum traps) using predefined institutional matrices.
   - Emits explainable **BUY**, **SELL**, **HOLD**, **WAIT**, and **NO TRADE** decisions.
3. **Machine Learning & Time-Series Models**:
   - Multi-horizon forecasting: **5m**, **15m**, **1h**, **1d**, and **5d**.
   - Model fleet: **XGBoost Regressor**, **LightGBM**, **Random Forest**, **ARIMA**, and **Naive Baseline**.
   - Generates 95% confidence bounds and uncertainty estimation.
4. **Explainable AI using SHAP**:
   - Global feature importance analysis.
   - Local prediction waterfall attributions highlighting positive vs negative drivers.
5. **Quantitative Strategy Backtesting Engine**:
   - Simulates 11 quantitative strategies with realistic slippage (0.05%) and transaction costs (0.03%).
   - Metrics: Total Return, Win Rate, Profit Factor, Sharpe Ratio, Sortino Ratio, Max Drawdown, and Equity Curves.
6. **Paper Trading Engine & Trade Journal**:
   - Virtual order execution with mark-to-market tracking, cash balances, and automated stop-loss/target exit triggers.
7. **Trade Loss Intelligence & Post-Mortem Autopsy**:
   - Diagnoses why trades failed (false breakouts, late entries, weak volume, adverse regime shifts).
   - Generates parameter audit tables (Wins vs Losses) and actionable strategy improvements.
8. **Portfolio Management & Risk Analytics**:
   - Value at Risk (1-day 95% and 99% VaR), CVaR, Beta, asset allocation, and stock correlation matrix.
9. **Scenario Analysis & Stress Testing**:
   - Simulates portfolio outcomes across 12 macroeconomic, geopolitical, and flash crash scenarios.

---

## 🖥️ Complete 20-Section Interactive Dashboard

The Streamlit cockpit covers all 20 modules organized into 6 intuitive categories:

| Category | Modules Included |
| :--- | :--- |
| **🌐 Market & Screener** | **1.** Market Overview Dashboard, **2.** Stock Screener Dashboard |
| **🔍 Intelligence & Agents** | **3.** Fundamental Analysis, **4.** Technical Analysis, **5.** Time-Series Nowcasting, **6.** Price Forecasting, **7.** AI Agent Intelligence, **8.** Trading Decision Cockpit |
| **📈 Trading & Strategies** | **9.** Strategy Backtesting, **10.** Scenario Analysis, **11.** Trade Journal, **12.** Trade Loss Intelligence |
| **💼 Portfolio & Risk** | **13.** Portfolio Management, **14.** Risk Analytics, **15.** SHAP Explainability |
| **🔔 Monitoring & Alerts** | **16.** Alerts & Notifications, **17.** Model Monitoring, **18.** Data Quality Monitoring |
| **📑 Reports & Settings** | **19.** Reports & Export Engine, **20.** System Settings Dashboard |

---

## 🏃 How to Run

### 1. Launch Interactive Streamlit Dashboard
```bash
python run_dashboard.py
```
*or directly via Streamlit:*
```bash
python -m streamlit run stockwise/app.py
```

### 2. Run Integration Test Suite
```bash
python stockwise/tests/test_stockwise.py
```

---

## 📂 Project Structure

```
personal project multi-model stock price/
├── run_dashboard.py              # Launcher script
├── README.md                     # System documentation
├── stockwise/
│   ├── __init__.py
│   ├── config.py                 # Universe metadata, risk parameters, thresholds
│   ├── app.py                    # Streamlit cockpit covering all 20 modules
│   ├── database/
│   │   ├── __init__.py
│   │   └── db_manager.py         # Relational database manager (SQLite / PostgreSQL)
│   ├── data/
│   │   ├── __init__.py
│   │   ├── data_fetcher.py       # NSE yfinance data collector with fallback generator
│   │   ├── preprocessor.py       # Data cleaning, missing values, anomaly detection
│   │   └── feature_engineering.py# 53+ indicators, candlestick patterns, regimes
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── fundamental_agent.py  # Agent 1: Solvency, P/E, growth, health scoring
│   │   ├── technical_agent.py    # Agent 2: Trend, RSI, MACD, volume surge, patterns
│   │   ├── risk_agent.py         # Agent 3: Position size, SL/TP, R:R calculation
│   │   └── orchestrator.py       # Central AI Orchestrator & conflict resolution
│   ├── models/
│   │   ├── __init__.py
│   │   ├── forecaster.py         # Multi-horizon forecasting (XGBoost, RF, ARIMA)
│   │   ├── nowcaster.py          # Real-time condition estimation & momentum drift
│   │   ├── model_evaluator.py    # MAE, RMSE, MAPE, Directional Accuracy
│   │   └── explainability.py     # SHAP TreeExplainer & waterfall attribution
│   ├── trading/
│   │   ├── __init__.py
│   │   ├── strategies.py         # 11 Quantitative and Multi-Agent strategies
│   │   ├── backtester.py         # Backtesting engine with slippage and fees
│   │   ├── paper_trader.py       # Virtual paper order execution & positions
│   │   └── loss_intelligence.py  # Post-trade loss autopsy and improvement engine
│   ├── portfolio/
│   │   ├── __init__.py
│   │   ├── portfolio_manager.py  # Real-time holdings, cash, sector allocation
│   │   ├── risk_analytics.py     # VaR, CVaR, Beta, stock correlation matrix
│   │   └── scenario_stress.py    # 12 Stress test scenarios & crash simulations
│   ├── screener/
│   │   ├── __init__.py
│   │   └── stock_screener.py     # Multi-factor stock scanner and ranking engine
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── alerts_manager.py     # Real-time breakout, RSI, and volume alert engine
│   │   ├── model_monitor.py      # Error tracking and concept drift detection
│   │   └── data_quality.py       # Data feed integrity and candle health checks
│   ├── reports/
│   │   ├── __init__.py
│   │   └── report_generator.py   # Analytical dossier generator (Markdown & CSV)
│   └── tests/
│       └── test_stockwise.py     # End-to-end integration test suite
```

---

## ⚖️ Compliance & Disclaimer
STOCKWISE AI is an analytical and educational decision-support platform designed for the Indian equity markets. All forecasts and algorithmic trading signals are probabilistic and do not guarantee profits. Real-money automated broker integration is not active in this development release. Always trade with prudent risk management.
