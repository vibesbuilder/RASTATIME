<?php

class Application_Form_PasswordChange extends Zend_Form
{
    public function init()
    {
        $this->setDecorators([
            ['ViewScript', ['viewScript' => 'form/password-change.phtml']],
        ]);

        $notEmptyValidator = Application_Form_Helper_ValidationTypes::overrideNotEmptyValidator();

        // RASTATIME 2026-12-09 - the length (6..80 characters before) is part
        // of the password policy now, see isValid().
        $this->addElement('password', 'password', [
            'label' => _('Password'),
            'required' => true,
            'filters' => ['stringTrim'],
            'validators' => [
                $notEmptyValidator,
            ],
            'decorators' => [
                'ViewHelper',
            ],
        ]);

        $this->addElement('password', 'password_confirm', [
            'label' => _('Confirm new password'),
            'required' => true,
            'filters' => ['stringTrim'],
            'validators' => [
                new Zend_Validate_Callback(function ($value, $context) {
                    return $value == $context['password'];
                }),
            ],
            'errorMessages' => [_('Password confirmation does not match your password.')],
            'decorators' => [
                'ViewHelper',
            ],
        ]);

        $this->addElement('submit', 'submit', [
            'label' => _('Save'),
            'ignore' => true,
            'class' => 'ui-button ui-widget ui-state-default ui-button-text-only center',
            'decorators' => [
                'ViewHelper',
            ],
        ]);
    }

    /** @var null|CcSubjs the account of the reset link (login, names, e-mail for the policy) */
    private $account;

    public function setAccount(?CcSubjs $account): self
    {
        $this->account = $account;

        return $this;
    }

    // RASTATIME 2026-12-09 - password policy (Application_Model_PasswordPolicy).
    public function isValid($data)
    {
        $valid = parent::isValid($data);
        $password = (string) $this->getValue('password');
        if ($password !== '') {
            $context = $this->account ? [
                'login' => $this->account->getDbLogin(),
                'first_name' => $this->account->getDbFirstName(),
                'last_name' => $this->account->getDbLastName(),
                'email' => $this->account->getDbEmail(),
            ] : [];
            $problems = Application_Model_PasswordPolicy::problems($password, $context);
            if ($problems) {
                $this->getElement('password')->addErrors($problems);
                $valid = false;
            }
        }

        return $valid;
    }
}
