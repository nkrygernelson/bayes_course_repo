# Task 1.1 

$$
p(\boldsymbol{y}, \boldsymbol{w}_1, \boldsymbol{w}_0, \boldsymbol{v}, \boldsymbol{z}, \tau, \sigma_0, \sigma_1) =
\left[\prod_{n=1}^{N} \mathcal{N}(y_n | \boldsymbol{w}_{z_n}^T \boldsymbol{x}_n, \sigma_{z_n}^2)
\text{Ber}(z_n | \sigma(\boldsymbol{v}^T \boldsymbol{x}_n))\right]
\mathcal{N}(\boldsymbol{w}_0 | \boldsymbol{0}, \tau^2 \boldsymbol{I})
$$

$$
\mathcal{N}(\boldsymbol{w}_1 | \boldsymbol{0}, \tau^2 \boldsymbol{I})\,
\mathcal{N}(\boldsymbol{v} | \boldsymbol{0}, \tau^2 \boldsymbol{I})\,
\mathcal{N}_+(\tau^2 | 0, 1)\,
\mathcal{N}_+(\sigma_0 | 0, 1)\,
\mathcal{N}_+(\sigma_1 | 0, 1)
$$
