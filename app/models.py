from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, UniqueConstraint

class Base(DeclarativeBase):
    pass

class CustomerDB(Base):
    __tablename__: "Customers"
    id:Mapped[int]= mapped_column(primary_key=True)
    name:Mapped[str]= mapped_column(String(100), nullable = False)
    email:Mapped[str]=mapped_column(unique=True,nullable = False)
    customer_id:Mapped[str]=mapped_column(unique=True,nullable = False)
    customer_scine:Mapped[int]=mapped_column(Integer,nuallable=False)
    Orders:Mapped[list["OrderDB"]]= relationship(back_populates="owner", cascade="all, delete-orphan")

class OrderDB(Base):
    __tablename__:"Orders"
    order_id:Mapped[int]=mapped_column(Integer,nullable=False)
    order_number:Mapped[int]=mapped_column(Integer, nullable=False)
    total_cents:Mapped[int]=mapped_column(Integer,nullable=False)
    owner_id:Mapped[int]=mapped_column(ForeignKey("Customer_id",ondelete="CASCADE"),nullable=False)
    
    owner:Mapped["CustomerDB"]= relationship(back_populates="Orders")


