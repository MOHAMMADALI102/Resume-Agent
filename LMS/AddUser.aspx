<%@ Page Language="C#" AutoEventWireup="true" CodeBehind="AddUser.aspx.cs" Inherits="LMS.AddUser" %>

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns="http://www.w3.org/1999/xhtml">
<head runat="server">
    <title></title>
</head>
<body>
    <form id="form1" runat="server">
    <div>
            <center>
            <h2>Add User</h2>

                <table>
                        <tr>
                            <td>User Name:</td>
                            <td>
                            <asp:TextBox ID="addusername" runat="server"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>User Type:</td>
                            <td>
                                <asp:DropDownList ID="DropDownList1" runat="server">
                                    <asp:ListItem>Student</asp:ListItem>
                                    <asp:ListItem>Faculty</asp:ListItem>
                                </asp:DropDownList>
                            </td>
                        </tr>
                        <tr>
                            <td>Password</td>
                            <td>
                                <asp:TextBox ID="addpassword" runat="server" TextMode="Password"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>Email:</td>
                            <td>
                            <asp:TextBox ID="addemail" runat="server"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>Phone:</td>
                            <td>
                            <asp:TextBox ID="addphone" runat="server"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>Registration Date:</td>
                            <td><asp:TextBox ID="registration" runat="server" TextMode="Date"></asp:TextBox></td>   
                        </tr> 
                </table>
                <asp:Button ID="Button1" runat="server" Text="Back" onclick="Button1_Click" 
                    Width="89px"/>&nbsp;
                <asp:Button ID="Button2" runat="server" Text="Submit" onclick="Button2_Click"/>
            </center>
    
    </div>
    </form>
</body>
</html>
