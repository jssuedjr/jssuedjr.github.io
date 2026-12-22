---
title: "Classical Single-Neuron Perceptron from a Statistical Perspective"
date: 2026-12-13
summary: "Implementation of perceptron and testing"
toc: true
draft: true
---

Quick Facts: 

- First developed: 1958
- Model paradigm: Supervised learning model
- Model objective: Binary classification  
- Statistical characteristics: Distribution-free learning,  

## Introduction

Today is the 1st day of my journey to learn more complex neural network systems. I want to start from the fundamental building block of modern neural networks: the perceptron. 

I want to understand the perceptron from a statistical lens even though it is essentially a deterministic model with a deterministic learning procedure. However, treating it as a statistical model reveals useful properties. One can also view it from a deterministic or geometric point of view but here I will stick with the statistical perspective. 

AI DISCLAIMER: I used the following books referenced below as well as AI to learn about the classical perceptron from a statistical perspective. I appreciate AI making education accessible, but I make sure that everything I write here is in my own words. 

## Notation

??? note "Expand notation"

    - $m$ := Number of observations.
    - $n$ := Number of input features.
    - $X$ := Scalar random input variable.
    - $x$ := Realization of the scalar random input variable $X$.
    - $\mathbf{X} \in \mathbb{R}^n$ := Random input vector.
    - $\mathbf{x} \in \mathbb{R}^n$ := Realization of the random input vector $\mathbf{X}$.
    - $Y$ := Random target variable.
    - $y$ := Realization of the random target variable $Y$.
    - $\hat{Y}$ := Random predicted target variable.
    - $\hat{y}$ := Realized predicted target value.
    - $Y_i$ := Random target variable corresponding to observation $i$.
    - $y_i$ := True target value of observation $i$.
    - $\hat{Y}_i$ := Random predicted target variable corresponding to observation $i$.
    - $\hat{y}_i$ := Predicted target value of observation $i$.
    - $X_i^{(j)}$ := Random variable of feature $j$ for observation $i$.
    - $x_i^{(j)}$ := Observed value of feature $j$ for observation $i$.
    - $\mathbf{X}_i \in \mathbb{R}^n$ := Random input vector corresponding to observation $i$.
    - $\mathbf{x}_i \in \mathbb{R}^n$ := Observed input vector for observation $i$.
    - $\mathbf{D} \in \mathbb{R}^{m \times n}$ := Observed input matrix (design matrix).
    - $\mathcal{D} := \{(\mathbf{x}_i,y_i)\}_{i=1}^{m}$ denotes the observed training dataset.
    - $\mathbf{w} \in \mathbb{R}^n$ := Weight vector.
    - $b \in \mathbb{R}$ := Bias term.
    - $\boldsymbol{\theta} := (\mathbf{w}, b)$ denotes the trainable parameters.
    - $\alpha$ := Learning rate.
    - $\phi$ := Activation function.
    - $f_{\boldsymbol{\theta}}$ := Prediction function parameterized by $\boldsymbol{\theta}$.
    - $\ell$ := Loss function for an individual observation.
    - $R(\boldsymbol{\theta})$ := Population risk.
    - $\hat{R}_m(\boldsymbol{\theta})$ := Empirical risk over $m$ observations.
    - $(\Omega,\mathcal{F},\mathbb{P})$ := Probability space.
    - $P_{\mathbf{X},Y}$ := Joint distribution of the input and target.
    - $P_{\mathbf{X}}$ := Marginal distribution of the input.
    - $P_{Y \mid \mathbf{X}}$ := Conditional distribution of the target given the input.
    - $p(\mathbf{x})$ := Conditional probability $\mathbb{P}(Y=1 \mid \mathbf{X}=\mathbf{x})$.
    - $\mathcal{H}$ := Hypothesis class.
    - $Z$ := Random net input (pre-activation).
    - $z$ := Realization of the net input.
    - $Z_i$ := Random net input corresponding to observation $i$.
    - $z_i$ := Observed net input corresponding to observation $i$.
    - $\mathbf{z} \in \mathbb{R}^m$ := Vector of net inputs for all observations.
    - $\mathbf{y} \in \{0,1\}^m$ := Vector of observed target values.
    - $\hat{\mathbf{y}} \in \{0,1\}^m$ := Vector of predicted target values.
    - $\mathbf{1}_m$ := Vector of ones of dimension $m$.
    - $\mathbb{1}_{\{A\}}$ := Indicator function of event or condition $A$.
    - $f^*$ := Bayes-optimal prediction function under zero-one loss.

## Motivation 

??? note "Summary of model characteristics"
    - Input features: $n$
    - Hidden layers: $0$
    - Trainable layers: $1$
    - Output neurons: $1$
    - Trainable parameters $\mathbf{\theta} = \{ \mathbf{w}, b \}$
    - Activation function: Step function
    - Learning mechanism: Perceptron learning algorithm
    - Model type: parametric, originally not statistical 

Was first developed as a way to model the human brain. A single perceptron was meant to represent a neuron, and multiple perceptrons formed connections to represent synapses. The "neurons" fire when its input exceeded a certain threshold, using an activation step function. 

Eventually it was used for nonlinear statistical modeling and was modified to suit this purpose. Smoother activation functions were used such as the sigmoid curve. 

## Model Architecture

![Perceptron model](images/Rosenblattperceptron.png){: style="display: block; margin: 24px auto; width: 70%;"}

The perceptron model or single-layer perceptron model is composed of a single neuron, but multiple neurons can be arranged to form multi-layer perceptron models.

The perceptron model consists of the following general components: 

- **Input vector** $\mathbf{x}_i = [x^{(1)}_{i}, x^{(2)}_{i}, \dots, x^{(n)}_{i}]^{\top} \in \mathbb{R}^n$: If $n$ features are used to predict the target value, the input vector encodes the i-th sample of the random vector composed of the $n$ features. The number of features is arbitrary. 
- **Weight vector** $\mathbf{w} \in \mathbb{R}^n$: There is one weight for each feature, which the model optimizes to give its best prediction based on how it perceives the importance of each feature. 
- **Net input**: $z_i = w^{(1)} X^{(1)}_i + w^{(2)} X^{(2)}_i \dots w^{(n)} X^{(n)}_i + b = \langle \mathbf{w}, \mathbf{X}_i \rangle + b \mathbf{1}_n$. 
- **Activation function** $\phi(\mathbf{Z})$: A function on the latent variables which is the network's representation of the input data. For a perceptron, there are no latent variables, so it's commonly named the 
- **Error/residual/loss function** $\mathcal{R}(\theta) = f(y_i, \hat{y}_t)$: Measures the relative difference between the true value and the prediction.
- **Set of optimizable parameters** $\mathbf{\theta} = \{ b, \mathbf{w} \}$: 
- **Learning mechanism**: Controls how the parameters are optimized and how fast they are optimized. The original rule was the perceptron learning algorithm introduced by Rosenblatt, but newer methods such as gradient descent can also be used. 

Since the goal of using the perceptron is to predict some target value (such as the output of a function we don't exactly know), we model the relationship between the input $\mathbf{X}_i$ and output $Y_i$, for a single observation as a linear combination of the weights. 

\begin{equation}
\hat{y}_i = \phi(z_i) = \phi(\langle \mathbf{w}, \mathbf{X}_i \rangle + \mathbf{1}_n b)
\end{equation}

We can also model the relationship in terms of the entire design matrix which stores all the observations: 

\begin{equation}
\hat{\mathbf{y}} = \phi(\mathbf{z}) = \phi(\mathbf{Xw} + b \mathbf{1}_n)
\end{equation}


## Model Pipeline (How does the model work?)

I was going to iniitally frame the perceptron model as a statistical system where the output of the model is a random class function (which assigns a sample to either one of the two binary classes), and the objective was to find the best separating line for the two classes that minimized a loss function... but then I realized it's easier to frame the perceptron as a type of hypothesis test, so that's what we shall do. Nonetheless, starting from either interpretation should produce the same results of analysis. 

let the probability spcae be... 
the goal is to.. 

Model has data inputted using input neurons, then the weights are optimized using a learning mechanism which uses an error function. 

## Learning Algorithm

The original learning algorithm uses a step activation function. 

The perceptron update rule learns one weight per feature $w^{(j)}$ that minimizes an error function 

## What data is best for this model? 

A single-layer perceptron is a linear classifier so it works with binary categorical data. 

It can also be used for linear regression with the right components. 

## Assumptions

No assumptions are required about the underlying distribution $P(Y \mid \mathbf{X})$

Using this model implicitly assumes that data is linearly separable for finite-convergence guarantees. 


## Guarantees and Limiting Behavior


## Limitations

Regularization is required to prevent overfitting the data. Typically this is done by adding a penalty term (such as a lagrangian multiplier) to the error function, or by stopping training early to prevent overfitting. 

The optimization can involve non-convexity if the error function is non-convex for instance.

Starting weights near zero means the model behaves more linearly and becomes more nonlinear as the weights increase. 

The scaling of the inputs determines the effective scaling of the weights, which can have a large effect of the quality of predictions. 


## Implementation 

Implemented using NumPy and tested on example data from scikit-learn. 

## Comparison to other models

Statistical forecasting models: Unlike statistical forecasting models, neural networks don't assume a specific  data-generating process behind the data used to train the model. You can model the perceptron from a statistical perspective, however, or a deterministic perspective. This has its trade-offs. 

If there are no hidden layers, the neural network and the identity activation function reduces down to a linear/multi-linear regression model. The difference is that the learning mechanism is different (NN's commonly use gradient descent instead of a deterministic loss function minimization procedure such as ordinary least squares).

If you instead use a sigmoid activation function and cross-entropy error function, the neural network reduces to a binary classification logistic regression model, whose parameters can be estimated by maximum likelihood.

## Extensions 

talk about alternative hypothesis of the distribution of the classes and the test determines whether an input to the test
comes from one class distribution or the other 

How can it be improved, and how does it relate to other models?

Use more than one neuron, and multiple layers. 

More perceptrons were added to form a network called a Multi-layer perceptron 

Using Bayesian probability for the parameters but this would make the model not distribution-free





[@statlearning]

[@rosenblatt1958]

