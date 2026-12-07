# ShowResponseEmailChange

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**EmailChange**](EmailChange.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_email_change import ShowResponseEmailChange

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseEmailChange from a JSON string
show_response_email_change_instance = ShowResponseEmailChange.from_json(json)
# print the JSON string representation of the object
print(ShowResponseEmailChange.to_json())

# convert the object into a dict
show_response_email_change_dict = show_response_email_change_instance.to_dict()
# create an instance of ShowResponseEmailChange from a dict
show_response_email_change_from_dict = ShowResponseEmailChange.from_dict(show_response_email_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


