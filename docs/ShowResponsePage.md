# ShowResponsePage

Represents the response for viewing or showing a specific resource.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**Page**](Page.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.show_response_page import ShowResponsePage

# TODO update the JSON string below
json = "{}"
# create an instance of ShowResponsePage from a JSON string
show_response_page_instance = ShowResponsePage.from_json(json)
# print the JSON string representation of the object
print(ShowResponsePage.to_json())

# convert the object into a dict
show_response_page_dict = show_response_page_instance.to_dict()
# create an instance of ShowResponsePage from a dict
show_response_page_from_dict = ShowResponsePage.from_dict(show_response_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


