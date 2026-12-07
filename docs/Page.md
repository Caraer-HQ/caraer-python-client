# Page


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entries** | [**List[Entry]**](Entry.md) |  | [optional] 
**next_cursor** | **str** |  | [optional] 
**capture_started_at** | **int** |  | [optional] 
**timeline_available** | **bool** |  | [optional] 
**form_submissions_available** | **bool** |  | [optional] 
**source_attribution_available** | **bool** |  | [optional] 

## Example

```python
from caraer_client.models.page import Page

# TODO update the JSON string below
json = "{}"
# create an instance of Page from a JSON string
page_instance = Page.from_json(json)
# print the JSON string representation of the object
print(Page.to_json())

# convert the object into a dict
page_dict = page_instance.to_dict()
# create an instance of Page from a dict
page_from_dict = Page.from_dict(page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


