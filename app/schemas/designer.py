from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class _DesignerBase(BaseModel):
    name: str = Field(examples=["Rin Horuma"])
    japanese: str = Field(examples=["ほるまりん"])
    bio: str = Field(
        examples=[
            'Rin Horuma is a manga artist and designer that is the original creator of the Medarot franchise and the author of the main manga series that ran in Comic BomBom from 1997-2003.\nIn addition to creating the overall concept and setting, he designed most of the characters and Medarots that appear in the series (specifically for Medarot 1-3, DS, 7, Dual, 8, and a handful from the other games).\nFrom 2007-2008, Rin Horuma wrote a short doujinshi series called Meda 2043 under the pseudonym "Horu0rin" (ほる○りん) as an unofficial continuation of the manga.\nWhen Medarot DS was announced in 2009, he became the official president of the in-universe "Medarot Company" and started a blog on the official Medarot website. The blog features posts about Medarot-related news and information on the design process, in addition to posts about his personal projects and everyday life.\nIn 2017 he start doing short humorous strips titled Medarot Tepid that ran in Weekly Medarot Communication.'
        ]
    )


class DesignerRead(_DesignerBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class DesignerCreate(_DesignerBase):
    pass


class DesignerUpdate(_DesignerBase):
    name: str | None = None
    japanese: str | None = None
    bio: str | None = None


class DesignerPaginatedList(BaseModel):
    designers: list[DesignerRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
