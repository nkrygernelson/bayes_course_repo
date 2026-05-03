# Week 2
Program for week 2

    Foundations of probabilistic machine learning
    Plugin approximations and Dirac's delta distribution
    Grid approximations
    Marginalization and posterior predictive distributions
    Applications to dose-response modelling

Videos

    Lecture2_part1 (re-cap of central points from last week, 6min)
    Lecture2_part2 (probabilistic machine learning, 21min)
    Lecture2_part3 (The plugin approximation, 12min)
    Lecture2_part4 (Grid approximations, 19min)
    Lecture2_part5 (Introduction to exercise, 17min)

Reading

    Murphy1: Sets of related random variables, sum/product rule, marginalization (Section 2.2.3, pages 38-39)
    Murphy1: Independence and conditional independence (Section 2.2.4, pages 39-40)
    Murphy1: Bernoulli & Binomial distributions and logistic regression (Section 2.4, pages 49-53)
    Murphy1: Univariate Gaussian distribution (Section 2.6-2.6.2, pages 57-59)
    Murphy1: Dirac's delta (Section 2.6.5, pages 60-61)
    Murphy1: Bayesian machine learning (Section 4.6.7-4.6.8.1, p. 147-152)
# Week 3
Program

    Linear Gaussian Systems & Bayesian Linear Regression
     Hyperparameter estimation via the marginal likelihood
     The evidence approximation

Videos

    Lecture3_part1 (Re-cap of central concepts from last week, 6min)
    Lecture3_part2 (Re-cap of multivariate gaussians, 14min)
    Lecture3_part3 (Re-cap of linear regression and supervised learning, 17min)
    Lecture3_part4 (Bayesian linear regression, 15min)
    Lecture3_part5 (The posterior predictive distribution, 15min)
    Lecture3_part6 (Dealing with hyperparameters, 13min)

Parts of videos 1-3 can be skipped if you are totally on top of all the concepts since they are more recapping in nature, whereas the core new stuff is in parts 4-6. However, if your knowledge on multivariate Gaussians and the probabilistic foundation of linear regression are rusty, I would recommend watching all the videos carefully.

I highly recommend everyone to carefully read and study the section on linear Gaussian systems (section 3.3, pages 86-92), since the material and equations in that section will be used throughout the course.

Reading

    Murphy1: Joint distributions for multiple random variables (Section 3.1, pages 77-80 )
    Murphy1: The multivariate Gaussian (normal) distribution (3.2-3.2.3, pages 80-84)
    Murphy1: Linear Gaussian systems (Section 3.3, pages 86-92)
    Murphy1: Linear regression re-cap (Section 11-11.2.2.1, pages 369-371)
    Murphy1: Deriving the MLE for noise variance (section 11.2.3.6, pages 377)
    Murphy1: Ridge regression and MAP estimation (11.3-11.3.1, pages 379-380)
    Murphy1: Bayesian linear regression (Section 11.7-, pages 403-409)
    Bishop: Model comparison and marginal likelihood (Section 3.4-3.5, pages 161-172)
# Week 4
Program

    A few words classical/frequentist statistics vs. Bayesian statistics
    Introduction to Bayesian methods for classification
    Bayesian logistic regression for classification
    The Laplace approximation

Videos

    Lecture 4 part 1 (summary of last week + a few words on graphical models, 20min)
    Lecture 4 part 2 (Bayesian statistics vs classical statistics, 5min)
    Lecture 4 part 3 (Bayesian methods for classification, 20min)
    Lecture 4 part 4 (Bayesian logistic regression for classification, 8min)
    Lecture 4 part 5 (The Laplace approximation, 10min)
    Lecture 4 part 6 (Evaluating the posterior predictive distribution, 13min)

Readings

    Graphical models: Section 3.6, pages 99-103
    Credibility/credible intervals: Section 4.6.6, pages 146-147
    Confidence intervals: Section 4.7.4, pages 157-158
    Credibility vs confidence intervals: Section 4.7.5, pages 158-159
    Binary logistic regression: Section 10.1-10.2.4, pages 337-343
    Bayesian Logistic Regression and the Laplace approximation: Section 10.5, pages 361-366

# Week 5
Program

    Distributions on function spaces
    Kernels and covariance functions
    Gaussian process for regression

Videos

    Lecture5 part 1 (from parameter space to function space)
    Lecture5 part 2 (a visual introduction)
    Lecture5 part 3 (Gaussian process regression)
    Lecture5 part 4 (Covariance functions)
    Lecture5 part 5 (Hyperparameters)

Reading

    Marginals and conditionals of a multivariate Gaussian, Section 3.2.3, page 84
    Kernels: Section 17-17.1,  pages 565-572
    Gaussian processes: Section 17.2-17.2.6.2, pages 572-578 (section 17.2.3 can be skipped)    
    Empirical priors: 4.6.5.3, pages 145-146

You can find addition information about stationary kernels in Murphy2:

    Stationary kernels: Sections 18.2.1 - 18.2.1.3 (pages 676-678) (Murphy2)

# Week 6

Program

    A few more words on kernel functions
    Gaussian processes for classification
    Neural networks for probabilistic modelling

Videos

    Lecture 6 part 1 (more on covariance functions, 17min)
    Lecture 6 part 2 (Gaussian process software and tools, 3min)
    Lecture 6 part 3 (Gaussian processes for binary classification, 22min)
    Lecture 6 part 4 (A bit on neural networks for probabilistic modelling, 11min)

Reading

    Murphy2: Sections 18.4-18.4.2 (pages 701-703)
    Murphy1: Sections 13.1-13.2.4 (pages 423-432)

# Week 7
Program

    Connections between Gaussian process and neural networks
    Models with non-Gaussian likelihoods (Generalized (non)-linear models)
    Generation error (Note: the example: "Example: the expected generalization error wrt. to the squared loss" in optional)
    Making optimal decisions under uncertainty using decision theory
    Entropy & Calibration

Videos

    Lecture 7 part 1 (GP and NNs)
    Lecture 7 part 2 (Non-Gaussian likelihoods)
    Lecture 7 part 3 (Defining the generalization error)
    Lecture 7 part 4 (Statistical/Bayesian decision theory)
    Lecture 7 part 5 (Calibration for classification models)

Reading

    Common univariate distributions, Section 2.7 (pages 61-65) in Murphy1
    Generalized linear models, Section 12.1 (pages 413-415)    Murphy1)
    Gaussian processes with non-Gaussian likelihoods, Section 18.4 (pages 693-697) in Murphy2
    Bayesian decision theory, Section 5.1-5.1.5 (pages 167-177) in Murphy1
    Evaluating predictive models and calibration, Section 14.2 (pages 572-576) in Murphy2
    Entropy, Section 6.1 (pages 205-206) in Murphy1
# Week 8
Program

    A few more words on calibration
    Monte Carlo methods
    Simple MC methods: Ancestral sampling, rejection sampling, importance sampling and transformations
    Markov Chain Monte Carlo (MCMC) and the Metropolis algorithm 

Videos

    Lecture 8 part 1 (More on calibration)
    Lecture 8 part 2 (Monte Carlo methods)
    Lecture 8 part 3 (Simple MC methods)
    Lecture 8 part 4 (MCMC and Metropolis algorithm)

Reading

    Monte Carlo methods, Section 11-11.5.3 (pages 477 - 486) in Murphy2
    Markov chain Monte Carlo, Section 12-12.2.3.3 (pages 492-498) in Murphy2

Some of you have asked for an additional resource for reading. In this case, you can consider pages 523-542 in the Bishop book.
# Week 9
Program

    A bit more MCMC theory
    Hamiltonian Monte Carlo
    The ULA/MALA algorithms
    MCMC convergence diagnostics

Videos

    Part 1: A bit more theory for MCMC (16mins)
    Part 2: Introduction to Hamiltonian Monte Carlo (10mins)
    Part 3: Hamiltonian Dynamics (23mins)
    Part 4: Hamiltonian Monte Carlo (15mins)
    Part 5: The ULA and MALA algorithms (8mins)
    Part 6: Convergence diagnostics (10mins)

Reading 

    Stationary distribution of a Markov chain, Section 2.6.4 (pages 51-55) in Murphy2
    Metropolis-Hastings, Section 12.2 (pages: 494-497) in Murphy2
    Hamiltonian Monte Carlo, Section 12.5 (pages: 510-518) in Murphy2
    MCMC convergence, Section 12.6 (pages: 518-526) in Murph2

# Week 10
Program

    Wrap up MCMC and sampling methods
    Introduction to variational inference:   Variational families &  The Kullback-Leibler divergence
    Coordinate-ascent variational inference (CAVI)
    Mixture models and the Dirichlet distribution
    Bayesian inference for Gaussian mixture models

Videos

    Lecture 10 part 1 (Wrapping up MCMC)
    Lecture 10 part 2 (Intro to VI, Kullback-Leibler divergence)
    Lecture 10 part 3 (Minimizing the KL-divergence via the ELBO)
    Lecture 10 part 4 (The CAVI algorithm)
    Lecture 10 part 5 (Mixture models and the Bayesian GMM)

Reading

    Student's t distribution, Section 2.2.2.3 (pages 11-12) in Murphy2
    Wishart distribution, Section 2.2.5.5 (page 19) in Murphy2 
    Dirichlet Distribution, Section 2.2.5.7 (pages 20-22) in Murphy2
    Mixture models, Section 28-28.2.1 (pages 919-922) in Murphy2
    KL-divergence, Section 2.7 (pages 55-56) in Murphy2
    Intro to variational inference, Section 10-10.1.3 (Pages 433 - 438) in Murphy2
    Coordinate Ascent VI, Section 10.3-10.3.5 (Pages 449 - 457) in Murphy2
    VI for GMM, Section 10.3.5-10.3.6.6 (Pages 457-464) in Murphy2

You can also find the same material in the Bishop book:

    Mixtures of Gaussians (p. 110-113, 430-435)
    Intro to variational inference (Bishop, Sec. 10.1, p. 462-474)
    Variational Mixture of Gaussians (Bishop, Sec 10.2, p. 474-485)
    Dirichlet (Bishop, p.76-77, p. 687)
    Gaussian-Wishart (Bishop, p. 97-102, p. 690)
    Student’s t (Bishop, p. 102-105, p. 691-692)
    Wishart (Bishop, p. 693)

If you find section 10.2 dense and difficult to read, then focus on the first part of the section (p. 474-476) for now on come back to the rest later.