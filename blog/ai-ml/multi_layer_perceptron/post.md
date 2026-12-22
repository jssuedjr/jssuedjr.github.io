---
title: "Multi-Layer Perceptron"
date: 2026-12-13
summary: "Implementation of perceptron and testing"
toc: true
draft: true
---

## Notation

    - $z_i$ := i-th latent variable (linear combination of inputs representing the information in the hidden layer)

## Motivation 

Was first developed as a way to model the human brain. A single perceptron was meant to represent a neuron, and multiple perceptrons formed connections to represent synapses. The "neurons" fire when its input exceeded a certain threshold, using an activation function, in this case a step function. 

Eventually it was used for nonlinear statistical modeling and was modified to suit this purpose. Smoother activation functions were used such as the sigmoid curve. 

## Model architecture

![Perceptron model](images/Rosenblattperceptron.png){: style="display: block; margin: 24px auto; width: 70%;"}

The perceptron model or single-layer perceptron model is composed of a single neuron but multiple neurons can be arranged to form multi-layer perceptron models.

The perceptron model consists of the following general components: 

- **Input vector** $\mathbf{x} \in \mathbb{R}^n$: Used to do this...
- **Weight vector** $\mathbf{w} \in \mathbb{R}^n$: Used for that...
- **Bias term** $b \in \mathbb{R}$: Does this...
- **Linear combination** $z = \mathbf{w}^\top \mathbf{x} + b$: Useful for...
- **Activation function** $\phi$: Used by this for that...
- **Error/residual/loss function** $\mathcal{R}(\theta) = f(y_i, \hat{y}_t)$: dd
- **Set of optimizable parameters** $\mathbf{\theta} = \{ \alpha, \}$: 
- **Learning mechanism**: this can be gradient descent, etc... 

## Model Pipeline (How does the model work?)

Model has data inputted using input neurons, then the weights are optimized using a learning mechanism which uses an error function. 

## What data is best for this model? 

Multi-layer perceptron models can be used for both regression or classification because $$\dots$$. 

Depending on the prediction problem, different components may need to be used. For instance, using the sum of squared errors for the error function is commonly used for regression, while cross-entropy is preferable for a classification problem along with a classifier function $G(x)$.

Multi-layer perceptrons can also be used for time-series forecasting but must be set up to do so.

## Assumptions

## Learning Algorithm

The perceptron learning algorithm uses a specific learning mechanism called backpropagation, which uses gradient descent.

Backpropagation involves doing a forward and backward sweep over the perceptron network 

## Guarantees


## Limitations

Regularization is required to prevent overfitting the data. Typically this is done by adding a penalty term (such as a lagrangian multiplier) to the error function, or by stopping training early to prevent overfitting. 

## Improvements

How can it be improved, and how does it relate to other models?

Use more than one neuron, and multiple layers. 

## Implementation 

Implemented using NumPy and tested on example data from scikit-learn. 

## Experimental Notes

## Comparison to other models

Statistical forecasting models: Unlike statistical forecasting models, neural networks don't assume a specific  data-generating process behind the data used to train the model. This has its trade-offs. 

If there are no hidden layers, the neural network and the identity activation function reduces down to a linear/multi-linear regression model. The difference is that the learning mechanism is different (NN's commonly use gradient descent instead of a deterministic loss function minimization procedure such as ordinary least squares).

If you instead use a sigmoid activation function and cross-entropy error function, the neural network reduces to a binary classification logistic regression model, whose parameters can be estimated by maximum likelihood.


[@statlearning]

[@rosenblatt1958]

