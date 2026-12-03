# CmsFormInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**allowed_property_types** | **List[str]** |  | [optional] 
**allowed_property_formats** | **List[str]** |  | [optional] 
**fields** | [**List[AppSettingFieldSchema]**](AppSettingFieldSchema.md) |  | [optional] 

## Example

```python
from caraer_client.models.cms_form_input import CmsFormInput

# TODO update the JSON string below
json = "{}"
# create an instance of CmsFormInput from a JSON string
cms_form_input_instance = CmsFormInput.from_json(json)
# print the JSON string representation of the object
print(CmsFormInput.to_json())

# convert the object into a dict
cms_form_input_dict = cms_form_input_instance.to_dict()
# create an instance of CmsFormInput from a dict
cms_form_input_from_dict = CmsFormInput.from_dict(cms_form_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


