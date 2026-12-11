# ShowResponseAssignment

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Assignment**](Assignment.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_assignment import ShowResponseAssignment

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseAssignment from a JSON string
show_response_assignment_instance = ShowResponseAssignment.from_json(json)
# print the JSON string representation of the object
print(ShowResponseAssignment.to_json())

# convert the object into a dict
show_response_assignment_dict = show_response_assignment_instance.to_dict()
# create an instance of ShowResponseAssignment from a dict
show_response_assignment_from_dict = ShowResponseAssignment.from_dict(show_response_assignment_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


