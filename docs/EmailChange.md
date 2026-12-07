# EmailChange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | [optional] 
**email** | **str** |  | [optional] 

## Example

```python
from caraer_client.models.email_change import EmailChange

# TODO update the JSON string below
json = "{}"
# create an instance of EmailChange from a JSON string
email_change_instance = EmailChange.from_json(json)
# print the JSON string representation of the object
print(EmailChange.to_json())

# convert the object into a dict
email_change_dict = email_change_instance.to_dict()
# create an instance of EmailChange from a dict
email_change_from_dict = EmailChange.from_dict(email_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


