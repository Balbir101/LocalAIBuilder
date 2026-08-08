from services.model_service import get_models, model_exists


print(get_models())


print(
    model_exists("gemma:2b")
)