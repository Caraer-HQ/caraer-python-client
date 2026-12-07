# Entry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**property_uuid** | **str** |  | [optional] 
**property_name** | **str** |  | [optional] 
**property_label** | **str** |  | [optional] 
**format** | **str** |  | [optional] 
**format_settings** | **object** |  | [optional] 
**options** | **object** |  | [optional] 
**previous** | **object** |  | [optional] 
**current** | **object** |  | [optional] 
**changed_at** | **int** |  | [optional] 
**source** | **str** |  | [optional] 
**actor_label** | **str** |  | [optional] 
**mcp_tool** | **str** |  | [optional] 
**restored_to** | **int** |  | [optional] 
**submission_uuid** | **str** |  | [optional] 
**form_label** | **str** |  | [optional] 
**submitted** | **object** |  | [optional] 

## Example

```python
from caraer_client.models.entry import Entry

# TODO update the JSON string below
json = "{}"
# create an instance of Entry from a JSON string
entry_instance = Entry.from_json(json)
# print the JSON string representation of the object
print(Entry.to_json())

# convert the object into a dict
entry_dict = entry_instance.to_dict()
# create an instance of Entry from a dict
entry_from_dict = Entry.from_dict(entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


