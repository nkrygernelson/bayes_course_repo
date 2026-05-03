'''
This file is used to defin the prob expression for the required quantities
'''
import jax.numpy as jnp
from jax.scipy.stats import norm
from jax.scipy.stats import halfnorm

def log_joint(x,y,theta):
    '''
    theta[0]:w_0
    theta[1]:w_1
    theta[2]:v
    theta[3]:tau
    theta[4]:simga_0^2
    theta[5]:sigma_1^2
    '''
    #start with the loop implementation
    arr = []
    v= theta[2]
    w_0 = theta[0]
    w_1 = theta[1]
    sigma_0_sq = theta[4]
    sigma_1_sq = theta[5]
    for i in range(x.shape[0]):
        x_i = x[i,:]
        y_i = y[i,:]
        pi = sigmoid(v.T@x_i)
        mean_0 = w_0.T@x_i
        mean_1 = w_1.T@x_i
        dist0 = norm(loc = mean_0, scale=sigma_0_sq)
        dist1 = norm(loc = mean_1, scale = sigma_1_sq)
        arr.append((dist0.logpdf(y_i)*pi + dist1.logpdf(y_i)*(1-pi)))
    #sum the arr and add the prior to get the log joint
    return sum(arr) + log_prior(x,y,theta)
    

def log_likelihood(x,y):
    return 

def log_scaled_post(x,y):
    return 

def sigmoid(u):
    return 1/(1+jnp.exp(-u))

def pi_prob(v,x_n):
    return 


def log_prior(theta):
    '''
    given the parameter values, return the prior prob
    theta[0]:w_0
    theta[1]:w_1
    theta[2]:v
    theta[3]:tau**2
    theta[4]:simga_0^2
    theta[5]:sigma_1^2
    '''
    v = theta[2]
    sigma_0_sq = theta[4]
    tau_sq = theta[3]
    
    base_prior = halfnorm(loc=0, scale= 1)
    logp = 0
    logp += halfnorm.logpdf(tau_sq) + halfnorm.logpdf()




    return
