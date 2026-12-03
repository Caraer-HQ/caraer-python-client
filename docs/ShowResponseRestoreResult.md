# ShowResponseRestoreResult

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**RestoreResult**](RestoreResult.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_restore_result import ShowResponseRestoreResult

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseRestoreResult from a JSON string
show_response_restore_result_instance = ShowResponseRestoreResult.from_json(json)
# print the JSON string representation of the object
print(ShowResponseRestoreResult.to_json())

# convert the object into a dict
show_response_restore_result_dict = show_response_restore_result_instance.to_dict()
# create an instance of ShowResponseRestoreResult from a dict
show_response_restore_result_from_dict = ShowResponseRestoreResult.from_dict(show_response_restore_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


