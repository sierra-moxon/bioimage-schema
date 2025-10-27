# Auto generated from bioimage_schema.yaml by pythongen.py version: 0.0.1
# Generation date: 2025-10-27T16:05:29
# Schema: bioimage_schema
#
# id: https://example.org/bioimage_schema
# description:
# license: https://creativecommons.org/publicdomain/zero/1.0/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)



metamodel_version = "1.7.0"
version = "0.0.1"

# Namespaces
EX = CurieNamespace('ex', 'https://example.org/bioimage_schema/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
SDO = CurieNamespace('sdo', 'https://schema.org/')
DEFAULT_ = EX


# Types

# Class references



@dataclass(repr=False)
class Image(YAMLRoot):
    """
    An image file
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EX["Image"]
    class_class_curie: ClassVar[str] = "ex:Image"
    class_name: ClassVar[str] = "Image"
    class_model_uri: ClassVar[URIRef] = EX.Image

    file_format: Optional[Union[str, "FileFormatEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.file_format is not None and not isinstance(self.file_format, FileFormatEnum):
            self.file_format = FileFormatEnum(self.file_format)

        super().__post_init__(**kwargs)


# Enumerations
class FileFormatEnum(EnumDefinitionImpl):
    """
    Enumeration of common image file formats
    """
    PNG = PermissibleValue(
        text="PNG",
        description="Portable Network Graphics")
    JPEG = PermissibleValue(
        text="JPEG",
        description="Joint Photographic Experts Group")
    TIFF = PermissibleValue(
        text="TIFF",
        description="Tagged Image File Format")
    BMP = PermissibleValue(
        text="BMP",
        description="Bitmap Image File")

    _defn = EnumDefinition(
        name="FileFormatEnum",
        description="Enumeration of common image file formats",
    )

# Slots
class slots:
    pass

slots.file_format = Slot(uri=EX.file_format, name="file_format", curie=EX.curie('file_format'),
                   model_uri=EX.file_format, domain=None, range=Optional[Union[str, "FileFormatEnum"]])
