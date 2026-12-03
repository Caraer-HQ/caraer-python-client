# SuccessResponseMapStringBoolean

Represents a standard successful response with a message and optional data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | **Dict[str, bool]** | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.success_response_map_string_boolean import SuccessResponseMapStringBoolean

# TODO update the JSON string below
json = "{}"
# create an instance of SuccessResponseMapStringBoolean from a JSON string
success_response_map_string_boolean_instance = SuccessResponseMapStringBoolean.from_json(json)
# print the JSON string representation of the object
print(SuccessResponseMapStringBoolean.to_json())

# convert the object into a dict
success_response_map_string_boolean_dict = success_response_map_string_boolean_instance.to_dict()
# create an instance of SuccessResponseMapStringBoolean from a dict
success_response_map_string_boolean_from_dict = SuccessResponseMapStringBoolean.from_dict(success_response_map_string_boolean_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


