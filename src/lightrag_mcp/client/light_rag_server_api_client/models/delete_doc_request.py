from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeleteDocRequest")


@_attrs_define
class DeleteDocRequest:
    """
    Attributes:
        doc_ids (list[str]): List of document IDs to delete
        delete_file (bool): Whether to delete the source file. Default is False.
        delete_llm_cache (bool): Whether to delete cached LLM extraction responses. Default is False.
    """

    doc_ids: list[str]
    delete_file: bool = False
    delete_llm_cache: bool = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        doc_ids = self.doc_ids
        delete_file = self.delete_file
        delete_llm_cache = self.delete_llm_cache

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "doc_ids": doc_ids,
                "delete_file": delete_file,
                "delete_llm_cache": delete_llm_cache,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        doc_ids = d.pop("doc_ids")
        delete_file = d.pop("delete_file", False)
        delete_llm_cache = d.pop("delete_llm_cache", False)

        delete_doc_request = cls(
            doc_ids=doc_ids,
            delete_file=delete_file,
            delete_llm_cache=delete_llm_cache,
        )

        delete_doc_request.additional_properties = d
        return delete_doc_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
