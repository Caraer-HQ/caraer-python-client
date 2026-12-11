# SetUserTeamRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**team_uuid** | **str** | The team UUID. Use null to unassign the user. | 

## Example

```python
from caraer_client.models.set_user_team_request import SetUserTeamRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SetUserTeamRequest from a JSON string
set_user_team_request_instance = SetUserTeamRequest.from_json(json)
# print the JSON string representation of the object
print(SetUserTeamRequest.to_json())

# convert the object into a dict
set_user_team_request_dict = set_user_team_request_instance.to_dict()
# create an instance of SetUserTeamRequest from a dict
set_user_team_request_from_dict = SetUserTeamRequest.from_dict(set_user_team_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


