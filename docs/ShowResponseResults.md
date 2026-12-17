# ShowResponseResults

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Results**](Results.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_results import ShowResponseResults

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseResults from a JSON string
show_response_results_instance = ShowResponseResults.from_json(json)
# print the JSON string representation of the object
print(ShowResponseResults.to_json())

# convert the object into a dict
show_response_results_dict = show_response_results_instance.to_dict()
# create an instance of ShowResponseResults from a dict
show_response_results_from_dict = ShowResponseResults.from_dict(show_response_results_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


