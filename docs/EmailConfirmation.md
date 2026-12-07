# EmailConfirmation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**request_id** | **str** |  | 
**code** | **str** |  | 

## Example

```python
from caraer_client.models.email_confirmation import EmailConfirmation

# TODO update the JSON string below
json = "{}"
# create an instance of EmailConfirmation from a JSON string
email_confirmation_instance = EmailConfirmation.from_json(json)
# print the JSON string representation of the object
print(EmailConfirmation.to_json())

# convert the object into a dict
email_confirmation_dict = email_confirmation_instance.to_dict()
# create an instance of EmailConfirmation from a dict
email_confirmation_from_dict = EmailConfirmation.from_dict(email_confirmation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


