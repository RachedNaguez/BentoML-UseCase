import bentoml
import numpy as np

@bentoml.service(
    name="iris_service",
)
class IrisService:
    def __init__(self):
        # Load the model directly into the service class
        self.model = bentoml.sklearn.load_model("iris_model:latest")

    @bentoml.api
    def predict(self, data: np.ndarray) -> np.ndarray:
        return self.model.predict(data)
