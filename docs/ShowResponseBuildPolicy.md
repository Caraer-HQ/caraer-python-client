# ShowResponseBuildPolicy

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**BuildPolicy**](BuildPolicy.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_build_policy import ShowResponseBuildPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseBuildPolicy from a JSON string
show_response_build_policy_instance = ShowResponseBuildPolicy.from_json(json)
# print the JSON string representation of the object
print(ShowResponseBuildPolicy.to_json())

# convert the object into a dict
show_response_build_policy_dict = show_response_build_policy_instance.to_dict()
# create an instance of ShowResponseBuildPolicy from a dict
show_response_build_policy_from_dict = ShowResponseBuildPolicy.from_dict(show_response_build_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


