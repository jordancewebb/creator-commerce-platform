import React, { useEffect, useState } from 'react';

export enum FormFieldType {
  Input = 'Input',
  Textarea = 'Textarea',
  Password = 'Password',
  Select = 'Select',
  Checkbox = 'Checkbox',
}

export interface FormFields {
  [fieldName: string]: FormFieldType;
}

export interface FormPopupProps {
  title?: string;
  fields: FormFields;
  values?: Record<string, string>;
  errors?: Record<string, string>;
  submitLabel?: string;
  isOpen: boolean;
  onSubmit: (values: Record<string, string>) => Promise<any>;
  onClose: () => void;
}

const fieldLabel = (key: string) => {
  const prettified = key
    .replace(/([A-Z])/g, ' $1')
    .replace(/[_-]/g, ' ')
    .trim();

  return prettified.charAt(0).toUpperCase() + prettified.slice(1);
};

const FormPopup = ({
  title = 'Form',
  fields,
  values = {},
  errors = {},
  submitLabel = 'Submit',
  isOpen,
  onSubmit,
  onClose,
}: FormPopupProps) => {
  const [formValues, setFormValues] = useState<Record<string, string>>({});
  const [formErrors, setFormErrors] = useState<Record<string, string>>(errors);
  const [submitError, setSubmitError] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    const initialValues = Object.keys(fields).reduce<Record<string, string>>(
      (acc, field) => {
        acc[field] = values[field] ?? '';
        return acc;
      },
      {}
    );

    setFormValues(initialValues);
  }, [fields, values]);

  useEffect(() => {
    setFormErrors(errors);
  }, [errors]);

  const handleChange = (field: string) => (
    event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>
  ) => {
    const value = event.target.type === 'checkbox'
      ? String((event.target as HTMLInputElement).checked)
      : event.target.value;

    setFormValues(prev => ({ ...prev, [field]: value }));
  };

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    setSubmitError('');
    setIsSubmitting(true);

    try {
      await onSubmit(formValues);
      onClose();
    } catch (error) {
      const message =
        error && typeof error === 'object' && 'message' in error
          ? String((error as { message: string }).message)
          : 'Unable to submit form';
      setSubmitError(message);
    } finally {
      setIsSubmitting(false);
    }
  };

  if (!isOpen) {
    return null;
  }

  return (
    <div className="form-popup-backdrop">
      <div className="form-popup-wrapper">
        <div className="form-popup-header">
          <h2>{title}</h2>
          <button type="button" onClick={onClose}>
            ×
          </button>
        </div>

        <form className="form-popup-form" onSubmit={handleSubmit}>
          {Object.entries(fields).map(([fieldName, fieldType]) => {
            const value = formValues[fieldName] ?? '';
            const error = formErrors[fieldName];
            const inputProps = {
              id: fieldName,
              name: fieldName,
              value,
              onChange: handleChange(fieldName),
              placeholder: fieldLabel(fieldName),
            };

            return (
              <div className="form-popup-field" key={fieldName}>
                <label htmlFor={fieldName}>{fieldLabel(fieldName)}</label>
                {fieldType === FormFieldType.Textarea ? (
                  <textarea {...inputProps} />
                ) : fieldType === FormFieldType.Checkbox ? (
                  <input
                    {...inputProps}
                    type="checkbox"
                    checked={value === 'true'}
                  />
                ) : (
                  <input
                    {...inputProps}
                    type={fieldType === FormFieldType.Password ? 'password' : 'text'}
                  />
                )}
                {error && <div className="form-popup-field-error">{error}</div>}
                <div className="form-popup-field-meta">{fieldType}</div>
              </div>
            );
          })}

          {submitError && <div className="form-popup-submit-error">{submitError}</div>}

          <div className="form-popup-actions">
            <button type="submit" disabled={isSubmitting}>
              {isSubmitting ? 'Submitting...' : submitLabel}
            </button>
            <button type="button" onClick={onClose}>
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default FormPopup;
