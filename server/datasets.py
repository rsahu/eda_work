from sklearn.datasets import load_iris, load_wine

def load_dataset(name):
    if name=="iris":
        return load_iris(as_frame=True).frame
    if name=="wine":
        return load_wine(as_frame=True).frame
    raise ValueError("unknown dataset")
