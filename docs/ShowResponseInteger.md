# ShowResponseInteger

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | **int** | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_integer import ShowResponseInteger

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseInteger from a JSON string
show_response_integer_instance = ShowResponseInteger.from_json(json)
# print the JSON string representation of the object
print(ShowResponseInteger.to_json())

# convert the object into a dict
show_response_integer_dict = show_response_integer_instance.to_dict()
# create an instance of ShowResponseInteger from a dict
show_response_integer_from_dict = ShowResponseInteger.from_dict(show_response_integer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


