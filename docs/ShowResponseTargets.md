# ShowResponseTargets

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Targets**](Targets.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_targets import ShowResponseTargets

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseTargets from a JSON string
show_response_targets_instance = ShowResponseTargets.from_json(json)
# print the JSON string representation of the object
print(ShowResponseTargets.to_json())

# convert the object into a dict
show_response_targets_dict = show_response_targets_instance.to_dict()
# create an instance of ShowResponseTargets from a dict
show_response_targets_from_dict = ShowResponseTargets.from_dict(show_response_targets_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


