# SuccessResponseListUsage

Represents a standard successful response with a message and optional data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**List[Usage]**](Usage.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.success_response_list_usage import SuccessResponseListUsage

# TODO update the JSON string below
json = "{}"
# create an instance of SuccessResponseListUsage from a JSON string
success_response_list_usage_instance = SuccessResponseListUsage.from_json(json)
# print the JSON string representation of the object
print(SuccessResponseListUsage.to_json())

# convert the object into a dict
success_response_list_usage_dict = success_response_list_usage_instance.to_dict()
# create an instance of SuccessResponseListUsage from a dict
success_response_list_usage_from_dict = SuccessResponseListUsage.from_dict(success_response_list_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


