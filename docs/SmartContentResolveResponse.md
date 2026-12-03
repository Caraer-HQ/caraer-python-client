# SmartContentResolveResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **object** |  | [optional] 
**resolved_at** | **int** |  | [optional] 
**timezone** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.smart_content_resolve_response import SmartContentResolveResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SmartContentResolveResponse from a JSON string
smart_content_resolve_response_instance = SmartContentResolveResponse.from_json(json)
# print the JSON string representation of the object
print(SmartContentResolveResponse.to_json())

# convert the object into a dict
smart_content_resolve_response_dict = smart_content_resolve_response_instance.to_dict()
# create an instance of SmartContentResolveResponse from a dict
smart_content_resolve_response_from_dict = SmartContentResolveResponse.from_dict(smart_content_resolve_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


