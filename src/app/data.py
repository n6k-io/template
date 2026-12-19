from n6k_fusion import PythonDatabase

db = PythonDatabase()


@db.table("alpha")
def alpha() -> dict[str, list[int]]:
    return {"a": [1, 2, 3], "b": [4, 5, 6]}


@db.table("beta")
def beta() -> dict[str, list[float]]:
    return {"a": [1.1, 2.2, 3.3], "b": [4.4, 5.5, 6.6]}
