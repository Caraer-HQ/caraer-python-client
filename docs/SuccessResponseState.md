# SuccessResponseState

Represents a standard successful response with a message and optional data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**State**](State.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.success_response_state import SuccessResponseState

# TODO update the JSON string below
json = "{}"
# create an instance of SuccessResponseState from a JSON string
success_response_state_instance = SuccessResponseState.from_json(json)
# print the JSON string representation of the object
print(SuccessResponseState.to_json())

# convert the object into a dict
success_response_state_dict = success_response_state_instance.to_dict()
# create an instance of SuccessResponseState from a dict
success_response_state_from_dict = SuccessResponseState.from_dict(success_response_state_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


