# supabase postgresql connection 

from sqlmodel import SQLModel, create_engine

# Use environment variables in production!
POSTGRES_URI = "postgresql://postgres.cotjlhxuzgtarfxmbwhe:Azliecv65757123@aws-0-ap-southeast-1.pooler.supabase.com:6543/postgres"
engine = create_engine(POSTGRES_URI, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)