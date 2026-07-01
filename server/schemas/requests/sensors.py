from typing import Annotated

from pydantic import BaseModel, Field, model_validator

class UpdateRange(BaseModel):
    min: float | None = None
    max: float | None = None

    @model_validator(mode='after')
    def validate(self):

        if self.max and self.min:
            if self.max < self.min:
                raise ValueError(
                    "The minimum value cannot be greater than the maximum value."
                )
            
        if self.max is None and self.min is None:
            raise ValueError(
                    "Provide at least one value to update"
                )
        return self
    
class UpdateInterval(BaseModel):
    name: str
    value: list[Annotated[int, Field(gt=0)]]