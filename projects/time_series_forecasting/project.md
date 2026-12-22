---
title: "Financial Time Series Forecasting & Uncertainty Analysis"
date: 2026-11-30
summary: "Empirical study of statistical and neural forecasting models for financial time series, analyzing out-of-sample performance, predictive distributions, and uncertainty quantification."
tools:
  - Python
  - NumPy
  - Matplotlib
  - Statistical Modeling
  - Neural Networks
paper_title: "An Empirical Comparison of Statistical Forecasting Methods Through Store and Stock Price Prediction (Work in Progress)"
pdf: "papers/paper.pdf"
thumbnail: "thumbnail/naive.png"
---

## Overview

This project originated as a group project for AMS 586 (Time Series Analysis) at Stony Brook University in Fall 2026, in collaboration with Haifeng Wu, Qiansheng Han, and Anzhi Ren. My focus is on financial time series forecasting, particularly the prediction of the next trading day's closing price of Tesla (TSLA) stock.

The central question is whether increasing the complexity of a forecasting model improves its out-of-sample predictive performance relative to a simple random walk benchmark. Rather than assuming that more sophisticated models necessarily produce better predictions, we investigate how their performance relates to the statistical properties of the observed time series and the assumptions underlying each model.

An important component of this project is **predictive uncertainty quantification**. In addition to generating point forecasts, we construct empirical predictive distributions using historical out-of-sample forecast errors to characterize uncertainty in future observations.

I intend to continue developing this project independently as a framework for studying classical statistical forecasting, deep learning, state-space models, and sequential Bayesian inference in financial time series.

**Project status:** Ongoing. The accompanying report is a working draft, and the results and discussion are still being documented.

## Forecasting Models

The original experiment compares four forecasting models:

| Model | Motivation |
|---|---|
| Random Walk | Establish a simple benchmark based on the most recent observed price. |
| Random Walk with Drift | Investigate whether accounting for an average price change improves forecasting. |
| ARIMA | Model linear temporal dependencies in a differenced time series. |
| Multilayer Perceptron (MLP) | Investigate whether nonlinear relationships can improve predictive accuracy. |

The models are evaluated on the same one-step-ahead closing-price prediction task. Each model may make different assumptions or use different transformations, but all forecasts are evaluated on the original price scale.

## What We Did

### Exploratory Data Analysis and Statistical Characterization

We examine historical daily TSLA closing prices obtained from Yahoo Finance, focusing on approximately five years of recent market history.

The statistical analysis considers the original price series, first differences, and logarithmic returns. These representations help investigate stationarity, serial dependence, and time-varying volatility.

The experimental framework includes autocorrelation and partial autocorrelation analysis, the Augmented Dickey–Fuller and KPSS stationarity tests, the Ljung–Box test, and tests for ARCH effects. These diagnostics help motivate model selection without establishing that any particular model is the true data-generating process.

### Rolling-Origin Backtesting

To evaluate forecasting performance under realistic information constraints, we partition the data chronologically into training, validation, and test sets.

The benchmark uses a fixed rolling estimation window of 252 trading observations, approximately one trading year. At each forecast origin, a model uses only the observations available at that time to generate a forecast for the next trading session.

Model specifications are selected using training and validation data, while the held-out test period is reserved for final evaluation. This framework is designed to avoid look-ahead bias and provide a consistent comparison between forecasting methods.

### Predictive Uncertainty

We use signed out-of-sample validation forecast errors to construct model-specific empirical predictive distributions and prediction intervals. This approach does not require imposing a Gaussian distribution on the forecast errors.

## Mathematical Approach

### Minimum Mean Squared Error Forecasting

Let $P_t$ denote the closing price at trading day $t$, and let $\mathcal{F}_t=\sigma(P_1,\ldots,P_t)$ represent the information available at time $t$.

Under squared-error loss and assuming finite second moments, the optimal one-step-ahead point forecast is the conditional expectation:

$$
\hat P^*_{t+1\mid t}
=\argmin_{a\in\mathbb{R}}\mathbb{E}[(P_{t+1}-a)^2\mid\mathcal{F}_t]
=\mathbb{E}[P_{t+1}\mid\mathcal{F}_t].
$$

Since the true conditional distribution is generally unknown, forecasting models attempt to approximate this conditional expectation using the available historical information.

### Conditional Mean Squared Error Decomposition

For an $\mathcal{F}_t$-measurable model forecast $\hat P^{(M)}_{t+1\mid t}$, the conditional mean squared error can be decomposed as

$$
\begin{aligned}
&\mathbb{E}[(P_{t+1}-\hat P^{(M)}_{t+1\mid t})^2\mid\mathcal{F}_t]\\
&=\operatorname{Var}(P_{t+1}\mid\mathcal{F}_t)\\
&\quad+\left(\mathbb{E}[P_{t+1}\mid\mathcal{F}_t]-\hat P^{(M)}_{t+1\mid t}\right)^2.
\end{aligned}
$$

The first term represents uncertainty that cannot be reduced by changing the point forecast while retaining the same information set. The second measures the discrepancy between the model forecast and the true conditional expectation.

This distinction motivates the comparison of models with different levels of complexity: a more flexible model may better approximate the conditional expectation, but it cannot eliminate the intrinsic uncertainty associated with future observations.

### The Random Walk Benchmark

Consider a random walk with zero conditional-mean increments:

$$
P_{t+1}=P_t+\varepsilon_{t+1},
\qquad
\mathbb{E}[\varepsilon_{t+1}\mid\mathcal{F}_t]=0.
$$

Under this assumption, the MMSE forecast is simply

$$
\hat P^*_{t+1\mid t}=P_t.
$$

If future increments are independent with common variance $\sigma^2$ and independent of the observed history, the $k$-step-ahead predictive variance is

$$
\operatorname{Var}(P_{t+k}\mid\mathcal{F}_t)=k\sigma^2.
$$

Thus, even though the point forecast remains unchanged across forecasting horizons, uncertainty increases with the horizon. If the zero conditional-mean assumption holds, no alternative one-step point forecast using the same information can achieve a lower expected squared error.

### Empirical Predictive Distributions

For a forecasting model $M$, define its realized one-step-ahead forecast error as

$$
e^{(M)}_{t+1\mid t}=p_{t+1}-\hat p^{(M)}_{t+1\mid t}.
$$

Given $n$ historical validation forecast errors, we estimate their cumulative distribution function by

$$
\hat F_E^{(M)}(x)=\frac{1}{n}\sum_{i=1}^{n}\mathbf{1}\{e_i^{(M)}\leq x\}.
$$

An approximation to the predictive CDF of the future closing price is obtained by translating this empirical distribution by the current point forecast:

$$
\hat F_{P_{t+1}\mid\mathcal{F}_t}^{(M)}(p)
=\hat F_E^{(M)}(p-\hat P^{(M)}_{t+1\mid t}).
$$

A nominal $100(1-\alpha)\%$ prediction interval can then be constructed using empirical error quantiles:

$$
\left[
\hat P^{(M)}_{t+1\mid t}+\hat q_{\alpha/2},
\hat P^{(M)}_{t+1\mid t}+\hat q_{1-\alpha/2}
\right].
$$

The empirical CDF is discrete; kernel density estimation can additionally provide a smooth visualization of the predictive distribution. The method relies on historical forecast errors being sufficiently representative of future uncertainty.

## Evaluation and Results

The evaluation framework compares point forecasts using out-of-sample error metrics, including MSE, RMSE, MAE, and mean forecast error. Predictive uncertainty is assessed using empirical prediction-interval coverage and average interval width.

The original experiment also considers a prospective forecast for the December 1, 2026 closing price of TSLA.

The comparative results, statistical diagnostics, and interpretation are currently being consolidated in the accompanying report. This section will be updated as the analysis is finalized.

## Limitations and Discussion

- **Nonstationarity and regime changes:** Historical market behavior may not adequately represent future market conditions.
- **Limited information:** The initial experiment focuses on historical closing prices rather than incorporating a broader set of financial and economic variables.
- **Model complexity and overfitting:** More expressive models may introduce estimation uncertainty without improving generalization.
- **Predictive calibration:** Pooling historical errors does not account directly for changes in conditional volatility. Using validation data for both model selection and calibration may also produce optimistic estimates.
- **Window selection:** The fixed rolling window is a modeling choice rather than a universally optimal estimation strategy.

## Future Research and Extensions

### Neural Networks and Deep Learning

I plan to extend the initial MLP comparison to more expressive temporal architectures, including recurrent neural networks, LSTMs, GRUs, temporal convolutional networks, and potentially attention-based and neural state-space models.

The objective is to investigate whether learned representations of historical observations can improve conditional-mean estimation, capture nonlinear temporal dependencies, or produce better-calibrated predictive distributions. I intend to implement and experiment with these models using PyTorch, while retaining the classical forecasting models as benchmarks.

### State-Space Models and Kalman Filtering

Another direction is to represent financial time series using latent stochastic states. For example, a linear Gaussian state-space model can be written as

$$
\begin{aligned}
x_t &= A_t x_{t-1}+w_t,\\
P_t &= H_t x_t+v_t,
\end{aligned}
$$

where $x_t$ is an unobserved state and $w_t$ and $v_t$ represent process and observation noise, respectively.

Under the linear Gaussian assumptions, the Kalman filter recursively estimates the latent state and its uncertainty as new observations become available. I am interested in investigating whether latent representations of price levels, trends, or other market dynamics provide useful forecasting information beyond the directly observed series.

Potential extensions include adaptive state-space models, extended and cubature Kalman filters, and particle filtering for nonlinear or non-Gaussian dynamics. Filtering and forecasting would be evaluated using only information available at each forecast origin; retrospective smoothing would be treated separately to avoid look-ahead bias.

### Hybrid Statistical and Neural Models

I would also like to investigate combinations of classical stochastic models and neural networks, such as learning state-transition functions, observation models, or time-varying noise parameters from data. These approaches could combine the recursive uncertainty propagation of Bayesian filters with the representational flexibility of deep learning.

### Volatility Modeling and Uncertainty Quantification

Additional directions include ARIMA-GARCH models, multivariate forecasting with exogenous variables, adaptive predictive calibration, and bootstrap methods for quantifying uncertainty in model parameters and comparative forecasting performance. I also plan to investigate alternative rolling and expanding estimation windows and longer forecasting horizons.

## Conclusion

This project provides a foundation for investigating the relationship between statistical assumptions, model complexity, and predictive performance in financial time series.

My longer-term objective is to develop a unified experimental framework for comparing classical statistical models, neural forecasting methods, and sequential Bayesian inference, with an emphasis on both predictive accuracy and uncertainty quantification under changing market conditions.
