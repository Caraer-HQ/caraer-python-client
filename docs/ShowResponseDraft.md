# ShowResponseDraft

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Draft**](Draft.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_draft import ShowResponseDraft

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponseDraft from a JSON string
show_response_draft_instance = ShowResponseDraft.from_json(json)
# print the JSON string representation of the object
print(ShowResponseDraft.to_json())

# convert the object into a dict
show_response_draft_dict = show_response_draft_instance.to_dict()
# create an instance of ShowResponseDraft from a dict
show_response_draft_from_dict = ShowResponseDraft.from_dict(show_response_draft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


