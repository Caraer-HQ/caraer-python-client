# ShowResponseListSuggestion

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**List[Suggestion]**](Suggestion.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_list_suggestion import ShowResponseListSuggestion

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseListSuggestion from a JSON string
show_response_list_suggestion_instance = ShowResponseListSuggestion.from_json(json)
# print the JSON string representation of the object
print(ShowResponseListSuggestion.to_json())

# convert the object into a dict
show_response_list_suggestion_dict = show_response_list_suggestion_instance.to_dict()
# create an instance of ShowResponseListSuggestion from a dict
show_response_list_suggestion_from_dict = ShowResponseListSuggestion.from_dict(show_response_list_suggestion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


