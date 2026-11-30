# Model deployment

FastAPI can expose a model through an HTTP endpoint. A health endpoint indicates that the process responds. A readiness endpoint checks whether the model is available to serve predictions.

Docker images package the runtime, dependencies, and application. Reproducible deployments pin dependencies, validate input, and keep credentials outside the image.
