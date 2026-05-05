import lancedb
import pyarrow as pa

db = lancedb.connect("./lancedb")

# The output dimension of text-embedding-3-small. LanceDB needs a fixed-size vector field defined upfront so it knows the schema before any data is inserted. 
EMBEDDING_DIM = 1536  #3072  # text-embedding-3-large output size

schema = pa.schema([
    pa.field("text", pa.utf8()),
    pa.field("vector", pa.list_(pa.float32(), EMBEDDING_DIM)),
])

def create_table():
    return db.create_table("documents", schema=schema, mode="overwrite")

def get_table():
    return db.open_table("documents")