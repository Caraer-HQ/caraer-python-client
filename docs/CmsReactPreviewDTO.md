# CmsReactPreviewDTO


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**artifact** | [**Descriptor**](Descriptor.md) |  | [optional] 
**props** | [**Props**](Props.md) |  | [optional] 
**asset_session** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.cms_react_preview_dto import CmsReactPreviewDTO

# TODO update the JSON string below
json = "{}"
# create an instance of CmsReactPreviewDTO from a JSON string
cms_react_preview_dto_instance = CmsReactPreviewDTO.from_json(json)
# print the JSON string representation of the object
print(CmsReactPreviewDTO.to_json())

# convert the object into a dict
cms_react_preview_dto_dict = cms_react_preview_dto_instance.to_dict()
# create an instance of CmsReactPreviewDTO from a dict
cms_react_preview_dto_from_dict = CmsReactPreviewDTO.from_dict(cms_react_preview_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


