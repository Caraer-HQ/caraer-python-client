# SmartContentResolveRequest

Resolve safe Smart Content notation without arbitrary Cypher. Exact internal tokens preserve native JSON values.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **object** |  | [optional] 
**context** | [**SmartContentContext**](SmartContentContext.md) |  | [optional] 

## Example

```python
from caraer_client.models.smart_content_resolve_request import SmartContentResolveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SmartContentResolveRequest from a JSON string
smart_content_resolve_request_instance = SmartContentResolveRequest.from_json(json)
# print the JSON string representation of the object
print(SmartContentResolveRequest.to_json())

# convert the object into a dict
smart_content_resolve_request_dict = smart_content_resolve_request_instance.to_dict()
# create an instance of SmartContentResolveRequest from a dict
smart_content_resolve_request_from_dict = SmartContentResolveRequest.from_dict(smart_content_resolve_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


