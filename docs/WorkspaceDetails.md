# WorkspaceDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**firstname** | **str** |  | 
**lastname** | **str** |  | 
**email** | **str** |  | 

## Example

```python
from caraer_client.models.workspace_details import WorkspaceDetails

# TODO update the JSON string below
json = "{}"
# create an instance of WorkspaceDetails from a JSON string
workspace_details_instance = WorkspaceDetails.from_json(json)
# print the JSON string representation of the object
print(WorkspaceDetails.to_json())

# convert the object into a dict
workspace_details_dict = workspace_details_instance.to_dict()
# create an instance of WorkspaceDetails from a dict
workspace_details_from_dict = WorkspaceDetails.from_dict(workspace_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


