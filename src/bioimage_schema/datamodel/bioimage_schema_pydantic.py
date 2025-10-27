from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "None"
version = "0.0.1"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )

    @model_serializer(mode='wrap', when_used='unless-none')
    def treat_empty_lists_as_none(
            self, handler: SerializerFunctionWrapHandler,
            info: SerializationInfo) -> dict[str, Any]:
        if info.exclude_none:
            _instance = self.model_copy()
            for field, field_info in type(_instance).model_fields.items():
                if getattr(_instance, field) == [] and not(
                        field_info.is_required()):
                    setattr(_instance, field, None)
        else:
            _instance = self
        return handler(_instance, info)



class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_curi_maps': ['semweb_context'],
     'default_prefix': 'ex',
     'id': 'https://example.org/bioimage_schema',
     'imports': ['linkml:types'],
     'license': 'https://creativecommons.org/publicdomain/zero/1.0/',
     'name': 'bioimage_schema',
     'prefixes': {'ex': {'prefix_prefix': 'ex',
                         'prefix_reference': 'https://example.org/bioimage_schema/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'sdo': {'prefix_prefix': 'sdo',
                          'prefix_reference': 'https://schema.org/'}},
     'source_file': 'src/bioimage_schema/schema/bioimage_schema.yaml',
     'title': 'Really basic LinkML model for demoing purposes'} )

class FileFormatEnum(str, Enum):
    """
    Enumeration of common image file formats
    """
    PNG = "PNG"
    """
    Portable Network Graphics
    """
    JPEG = "JPEG"
    """
    Joint Photographic Experts Group
    """
    TIFF = "TIFF"
    """
    Tagged Image File Format
    """
    BMP = "BMP"
    """
    Bitmap Image File
    """



class Image(ConfiguredBaseModel):
    """
    An image file
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://example.org/bioimage_schema'})

    file_format: Optional[FileFormatEnum] = Field(default=None, description="""The file format of the image""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
Image.model_rebuild()
