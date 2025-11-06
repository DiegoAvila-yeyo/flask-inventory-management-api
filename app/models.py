from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///inventario.db"
engine = create_engine(DATABASE_URL)

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)
    stock = Column(Integer)
    
    def __repr__(self):
      
        return f"<Product(name='{self.name}', price={self.price}, stock={self.stock})>" 

Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
if __name__ == '__main__':
    db = SessionLocal()
    
    products_initial = [
        {"name": "Latte Matcha", "price": 50.00, "stock": 150},
        {"name": "American Coffee", "price": 25.00, "stock": 50},
        {"name": "Double Espresso", "price": 45.00, "stock": 80},
    ]
    
    if db.query(Product).count() == 0:
        for p in products_initial:
            new_product = Product(
                name=p["name"],
                price=p["price"],
                stock=p["stock"]
            )
            db.add(new_product) 
        db.commit()
        print("✅ Database 'inventario.db' created and initial data inserted.")
    else:
        print("Database already contains data.")
        
    db.close()