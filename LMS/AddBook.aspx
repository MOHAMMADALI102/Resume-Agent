<%@ Page Language="C#" AutoEventWireup="true" CodeBehind="AddBook.aspx.cs" Inherits="LMS.AddBook" %>

<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">

<html xmlns="http://www.w3.org/1999/xhtml">
<head runat="server">
    <title></title>
</head>
<body>
    <form id="form1" runat="server">
    <div>
            <center>
            <h2>Add Book</h2>

                <table>
                        <tr>
                            <td>Book Title:</td>
                            <td>
                            <asp:TextBox ID="addbook" runat="server"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>Book Author:</td>
                            <td>
                            <asp:TextBox ID="addauthor" runat="server"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>Book Category:</td>
                            <td>
                            <asp:TextBox ID="addcategory" runat="server"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>ISBN:</td>
                            <td>
                            <asp:TextBox ID="addisbm" runat="server"></asp:TextBox>
                            </td>
                        </tr>
                        <tr>
                            <td>Total Book:</td>
                            <td><asp:TextBox ID="addtotal" runat="server"></asp:TextBox></td>   
                        </tr> 
                </table>
                <asp:Button ID="Button1" runat="server" Text="Back" onclick="Button1_Click" 
                    Width="97px" />
                <asp:Button ID="Button2" runat="server" Text="Submit" onclick="Button2_Click" 
                    style="margin-left: 90px"/>
            </center>


    
    </div>
    </form>
</body>
</html>
