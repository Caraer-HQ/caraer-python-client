# SmartContentContext

Optional matching-record identity and independent IANA timezone. Object and recordUuid must be supplied together.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **str** |  | [optional] 
**record_uuid** | **str** |  | [optional] 
**timezone** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.smart_content_context import SmartContentContext

# TODO update the JSON string below
json = "{}"
# create an instance of SmartContentContext from a JSON string
smart_content_context_instance = SmartContentContext.from_json(json)
# print the JSON string representation of the object
print(SmartContentContext.to_json())

# convert the object into a dict
smart_content_context_dict = smart_content_context_instance.to_dict()
# create an instance of SmartContentContext from a dict
smart_content_context_from_dict = SmartContentContext.from_dict(smart_content_context_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


