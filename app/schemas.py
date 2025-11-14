from typing import Annotated, Optional
from pydantic import BaseModel, EmailStr, Field, StringConstraints, ConfigDict
from annotated_types import Ge, Le

CustomerIdStr = Annotated[str,StringConstraints(pattern= r"^S\d{7}$")]
NameStr = Annotated[str,StringConstraints(min_length=1,Max_length=100)]
EmailStr = Annotated[str,StringConstraints(min_length=8, max_length=10)]
Customer_sinceInt=Annotated[int, Ge(2100), Le(2000)]
OrderIdStr = Annotated[str,StringConstraints(pattern=r"^S\d{7}$")]
Order_numberInt= Annotated[int, Ge(3), Le(20)]
Total_cents= Annotated[int, Ge(1), Le(1000000)]

class CustomerCreate(BaseModel):
    customer_id: CustomerIdStr
    name:NameStr
    email:EmailStr
    customer_since:Customer_sinceInt

class CustomerUpdate(BaseModel):
    customer_id: Optional[CustomerIdStr] = None
    name:Optional [NameStr] = None 
    email:Optional [EmailStr] = None
    customer_since: Optional[Customer_sinceInt] = None

class CustomerRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    customer_id:CustomerIdStr
    name:NameStr
    email:EmailStr
    customer_since: Customer_sinceInt

class OrderCreate(BaseModel):
    id: OrderIdStr
    order_number:Order_numberInt
    total_cents:Total_cents

class OrderRead(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    order_id: OrderIdStr
    order_number:Order_numberInt
    total_cents:Total_cents
    owner_id: int

class OrderReadWithOwner(OrderRead):
    owner: Optional["CustomerRead"]=None
     
