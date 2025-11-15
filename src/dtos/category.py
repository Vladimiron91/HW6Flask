class CategoryResponseDTO(BaseDTO, IDMixin):
    name: str

class CategoryBaseDTO(BaseModel):
    name: str
    model_config = ConfigDict(from_attributes=True)


class CategoryCreateDTO(CategoryBaseDTO):
    pass


class CategoryResponseDTO(CategoryBaseDTO):
    id: int